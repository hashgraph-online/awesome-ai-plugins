#!/usr/bin/env python3
"""Validate new Awesome AI Plugins README contributions.

The catalog stores links to source repositories rather than plugin code.  This
validator therefore checks the contribution at the same boundary a maintainer
reviews it:

* only newly added Community Plugins entries are considered;
* catalog format and discovery failures are hard errors; and
* maintainer-owned scanner CI is inspected as advisory metadata, not a merge gate.

The workflow that calls this script emits a matrix of source repositories.  A
follow-up job scans each repository independently. Scanner absence, findings, or
outage do not fail the required contribution check.
"""

from __future__ import annotations

import argparse
import base64
from collections import Counter
import difflib
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover - exercised in minimal runners
    yaml = None

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"
REQUEST_TIMEOUT_SECONDS = 30
MAX_WORKFLOW_BYTES = 512 * 1024
MAX_GITHUB_JSON_BYTES = 4 * 1024 * 1024
MAX_SOURCE_TREE_BYTES = 16 * 1024 * 1024
USER_AGENT = "awesome-ai-plugins-contribution-validator"

README_ENTRY_RE = re.compile(
    r"^- \[([^\]]+)\]\((https://github\.com/"
    r"([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)(?:[?#][^)]*)?)\)\s*[-\u2013\u2014]\s*(.+)$",
    re.MULTILINE,
)


@dataclass(frozen=True)
class Contribution:
    display_name: str
    url: str
    owner: str
    repo: str
    description: str


@dataclass(frozen=True)
class ScannerCiInspection:
    status: str
    workflow_paths: tuple[str, ...] = ()
    detail: str = ""


@dataclass(frozen=True)
class EcosystemEvidence:
    """Recognized install or integration surfaces in a source repository."""

    surfaces: tuple[str, ...]
    guard_signals: tuple[str, ...] = ()

    @property
    def has_skill(self) -> bool:
        return "agent-skills" in self.surfaces


@dataclass(frozen=True)
class OpenPullRequest:
    number: int
    title: str
    head_repository: str
    head_ref: str
    head_sha: str
    base_ref: str
    base_sha: str
    author_login: str = ""


class ValidationError(Exception):
    """A user-facing contribution validation error."""


def workflow_has_ci_trigger(document: object) -> bool:
    """Return whether a parsed workflow runs on push or pull_request."""

    if not isinstance(document, dict):
        return False

    # PyYAML's YAML 1.1 resolver can load the key ``on`` as True.
    trigger = document.get("on", document.get(True))
    if isinstance(trigger, str):
        return trigger in {"push", "pull_request"}
    if isinstance(trigger, list):
        return any(item in {"push", "pull_request"} for item in trigger)
    if isinstance(trigger, dict):
        return any(key in {"push", "pull_request"} for key in trigger)
    return False


def scanner_steps(document: object) -> list[str]:
    """Return scanner action references from parsed workflow steps."""

    if not isinstance(document, dict):
        return []
    jobs = document.get("jobs")
    if not isinstance(jobs, dict):
        return []

    references: list[str] = []
    for job in jobs.values():
        if not isinstance(job, dict):
            continue
        steps = job.get("steps")
        if not isinstance(steps, list):
            continue
        for step in steps:
            if not isinstance(step, dict):
                continue
            uses = step.get("uses")
            if not isinstance(uses, str):
                continue
            normalized = uses.strip()
            if normalized.lower().startswith("hashgraph-online/ai-plugin-scanner-action@"):
                references.append(normalized)
    return references


def parse_workflow_document(name: str, text: str) -> object:
    """Parse workflow YAML with a safe loader and a clear dependency error."""

    if yaml is None:
        raise ValidationError(
            "PyYAML is required to inspect source workflows; install PyYAML before running validation"
        )
    try:
        return yaml.safe_load(text)
    except yaml.YAMLError as error:
        raise ValidationError(f"{name} is not valid workflow YAML: {error}") from error


def git(*args: str) -> str:
    """Run a read-only git command in the repository and return stdout."""

    result = subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return ""
    return result.stdout.strip()


def normalize_url(url: str) -> str:
    """Normalize a GitHub repository URL for change-set comparison."""

    return url.rstrip("/").removesuffix(".git").lower()


def current_readme_section(readme_lines: list[str], line_number: int) -> str:
    """Return the nearest level-two heading before a 1-based line number."""

    heading = ""
    for index, line in enumerate(readme_lines, start=1):
        if index > line_number:
            break
        match = re.match(r"^##\s+(.+?)\s*$", line)
        if match:
            heading = match.group(1).strip()
    return heading


def readme_urls_in_section(readme: str, section: str) -> set[str]:
    """Return normalized repository URLs listed beneath one level-two heading."""

    current_section = ""
    urls: set[str] = set()
    for line in readme.splitlines():
        heading = re.match(r"^##\s+(.+?)\s*$", line)
        if heading:
            current_section = heading.group(1).strip()
            continue
        if current_section != section:
            continue
        match = README_ENTRY_RE.match(line.strip())
        if match:
            urls.add(normalize_url(match.group(2)))
    return urls


def readme_listing_signatures_in_section(
    readme: str, section: str
) -> set[tuple[str, str, str]]:
    """Return name, normalized URL and description for rows in one section."""

    current_section = ""
    signatures: set[tuple[str, str, str]] = set()
    for line in readme.splitlines():
        heading = re.match(r"^##\s+(.+?)\s*$", line)
        if heading:
            current_section = heading.group(1).strip()
            continue
        if current_section != section:
            continue
        match = README_ENTRY_RE.match(line.strip())
        if match:
            signatures.add(
                (match.group(1).strip(), normalize_url(match.group(2)), match.group(5).strip())
            )
    return signatures


def get_new_readme_entries_from_diff(diff: str, base_readme: str, head_readme: str) -> list[Contribution]:
    """Find added or revised Community Plugins rows in a README diff."""

    if not diff:
        return []

    base_signatures = readme_listing_signatures_in_section(base_readme, "Community Plugins")
    readme_lines = head_readme.splitlines()

    entries: list[Contribution] = []
    seen_urls: set[str] = set()
    added_line_number = 0
    for line in diff.splitlines():
        if line.startswith("@@"):
            hunk = re.search(r"\+(\d+)", line)
            added_line_number = int(hunk.group(1)) if hunk else 0
            continue
        if line.startswith("+") and not line.startswith("+++"):
            content = line[1:]
            match = README_ENTRY_RE.match(content.strip())
            if match and current_readme_section(readme_lines, added_line_number) == "Community Plugins":
                url = normalize_url(match.group(2))
                signature = (match.group(1).strip(), url, match.group(5).strip())
                if signature not in base_signatures and url not in seen_urls:
                    seen_urls.add(url)
                    entries.append(
                        Contribution(
                            display_name=match.group(1).strip(),
                            url=match.group(2).strip(),
                            owner=match.group(3),
                            repo=match.group(4),
                            description=match.group(5).strip(),
                        )
                    )
            added_line_number += 1
            continue
        if not line.startswith("-"):
            added_line_number += 1

    return entries


def get_new_readme_entries(base_ref: str) -> list[Contribution]:
    """Find added or revised Community Plugins rows in the local README diff."""

    diff = git("diff", base_ref, "--", "README.md")
    if not diff or not README_PATH.exists():
        return []

    base_readme = git("show", f"{base_ref}:README.md")
    head_readme = README_PATH.read_text(encoding="utf-8")
    return get_new_readme_entries_from_diff(diff, base_readme, head_readme)


def request_bytes(url: str, *, max_bytes: int = MAX_WORKFLOW_BYTES) -> bytes:
    """Fetch a bounded GitHub API/raw response."""

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = Request(url, headers=headers)
    try:
        with urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            content_length = response.headers.get("Content-Length")
            if content_length and int(content_length) > max_bytes:
                raise ValidationError(f"response is larger than {max_bytes} bytes")
            payload = response.read(max_bytes + 1)
    except HTTPError as error:
        if error.code == 404:
            raise ValidationError("source repository or workflow directory was not found") from error
        raise ValidationError(f"GitHub returned HTTP {error.code}") from error
    except (URLError, TimeoutError, OSError) as error:
        raise ValidationError(f"could not fetch GitHub metadata: {error}") from error

    if len(payload) > max_bytes:
        raise ValidationError(f"response is larger than {max_bytes} bytes")
    return payload


def github_json(url: str, *, max_bytes: int = MAX_GITHUB_JSON_BYTES) -> object:
    """Fetch a bounded GitHub API JSON response."""

    try:
        return json.loads(request_bytes(url, max_bytes=max_bytes).decode("utf-8"))
    except json.JSONDecodeError as error:
        raise ValidationError(f"GitHub returned invalid JSON for {url}") from error


def github_api_list(url: str) -> list[dict[str, object]]:
    """Fetch all pages from a GitHub API list endpoint."""

    values: list[dict[str, object]] = []
    page = 1
    while True:
        separator = "&" if "?" in url else "?"
        payload = github_json(f"{url}{separator}{urlencode({'per_page': 100, 'page': page})}")
        if not isinstance(payload, list):
            raise ValidationError(f"GitHub returned a non-list response for {url}")
        page_values = [item for item in payload if isinstance(item, dict)]
        values.extend(page_values)
        if len(payload) < 100:
            return values
        page += 1


def content_file(repository: str, path: str, ref: str) -> str:
    """Read a UTF-8 file from a public repository at an exact ref."""

    url = f"https://api.github.com/repos/{repository}/contents/{path}?{urlencode({'ref': ref})}"
    payload = github_json(url)
    if not isinstance(payload, dict):
        raise ValidationError(f"{repository}/{path} is not a file")
    encoded = payload.get("content")
    if not isinstance(encoded, str):
        raise ValidationError(f"GitHub did not return content for {repository}/{path}")
    try:
        return base64.b64decode(encoded, validate=False).decode("utf-8")
    except (ValueError, UnicodeDecodeError) as error:
        raise ValidationError(f"Could not decode {repository}/{path}") from error


def workflow_files(owner: str, repo: str) -> list[tuple[str, str]]:
    """Return (filename, text) pairs for a source repository's workflows."""

    api_url = f"https://api.github.com/repos/{owner}/{repo}/contents/.github/workflows"
    payload = json.loads(request_bytes(api_url).decode("utf-8"))
    if not isinstance(payload, list):
        raise ValidationError(".github/workflows is not a directory")

    files: list[tuple[str, str]] = []
    for item in payload:
        if not isinstance(item, dict) or item.get("type") != "file":
            continue
        name = str(item.get("name", ""))
        if not name.lower().endswith((".yml", ".yaml")):
            continue
        download_url = item.get("download_url")
        if not isinstance(download_url, str) or not download_url:
            continue
        text = request_bytes(download_url).decode("utf-8", errors="replace")
        files.append((name, text))
    return files


def ensure_public_github_repository(contribution: Contribution) -> str | None:
    """Fail catalog validation when the source repository is not reachable.

    Returns the default branch when GitHub reports a conservative branch name.
    """

    url = f"https://api.github.com/repos/{contribution.owner}/{contribution.repo}"
    try:
        payload = github_json(url)
    except ValidationError as error:
        raise ValidationError(
            f"{contribution.url} is not a reachable public GitHub repository: {error}"
        ) from error
    if not isinstance(payload, dict):
        raise ValidationError(
            f"{contribution.url} is not a reachable public GitHub repository"
        )
    branch = payload.get("default_branch")
    if isinstance(branch, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]{0,99}", branch) and ".." not in branch:
        return branch
    return None


KNOWN_MANIFESTS = {
    ".claude-plugin/plugin.json": "claude-code",
    ".codex-plugin/plugin.json": "codex",
    ".grok-plugin/plugin.json": "grok",
    ".kimi-plugin/plugin.json": "kimi",
    "kimi.plugin.json": "kimi",
    "dsh.bundle": "deepseek-harness",
    ".mcp.json": "mcp",
    "mcp.json": "mcp",
    "herdr-plugin.toml": "herdr",
}
INSTALL_EVIDENCE_RE = re.compile(
    r"(?i)(?:npx\s+skills\s+add|agent\s+skills?|mcp\s+server|"
    r"model\s+context\s+protocol|(?:claude|codex|grok|kimi|herdr|opencode)\s+plugin|"
    r"dsh\s+plugin|"
    r"(?m:^[ \t]*(?:\$[ \t]+)?|`)hermes[ \t]+plugins[ \t]+enable[ \t]+"
    r"[a-z0-9][a-z0-9_-]*(?=`|[ \t]*\r?(?:\n|$))|"
    r"(?m:^[ \t]*(?:\$[ \t]+)?|`)omp[ \t]+plugin[ \t]+install[ \t]+"
    r"[a-z0-9][a-z0-9._-]*@[a-z0-9][a-z0-9._-]*(?=`|[ \t]*\r?(?:\n|$))|"
    r"(?m:^[ \t]*(?:\$[ \t]+)?|`)pi-roam[ \t]+plugin[ \t]+install[ \t]+"
    r"(?:npm:[a-z0-9][a-z0-9._/@^-]*|"
    r"git:github\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*(?:@[A-Za-z0-9._/-]+)?)"
    r"(?:[ \t]+--yes)?(?=`|[ \t]*\r?(?:\n|$)))"
)
GUARD_SIGNAL_PATTERNS = (
    ("system-of-record", re.compile(r"\bsystem of record\b", re.I)),
    ("write-verification", re.compile(r"\b(?:verify|verif(?:ies|y|ied|ication))\b.{0,40}\bwrite|\bwrite.{0,40}\bverif", re.I | re.S)),
    ("receipts", re.compile(r"\b(?:write|audit|signed|proof)\s+receipts?\b|\breceipts?\b", re.I)),
    ("reconciliation", re.compile(r"\breconcil(?:e|iation|ing|es)\b|\bstate integrity\b", re.I)),
    ("approval-controls", re.compile(r"\b(?:approval|approvals|approval gate|human[- ]in[- ]the[- ]loop)\b", re.I)),
    ("drift-detection", re.compile(r"\b(?:drift detection|detect(?:s|ing)? drift|capability drift)\b", re.I)),
    ("audit-trail", re.compile(r"\baudit trail\b|\bprovenance\b", re.I)),
)


def guard_signals(text: str) -> tuple[str, ...]:
    return tuple(label for label, pattern in GUARD_SIGNAL_PATTERNS if pattern.search(text))


def source_ecosystem_evidence(contribution: Contribution, default_branch: str) -> EcosystemEvidence:
    """Find conservative evidence that a source repo is an AI extension."""

    tree_url = (
        f"https://api.github.com/repos/{contribution.owner}/{contribution.repo}"
        f"/git/trees/{quote(default_branch, safe='')}?recursive=1"
    )
    # Recursive trees include per-entry metadata, which can exceed the generic JSON budget.
    payload = github_json(tree_url, max_bytes=MAX_SOURCE_TREE_BYTES)
    paths = (
        {
            item.get("path")
            for item in payload.get("tree", [])
            if isinstance(item, dict) and isinstance(item.get("path"), str)
        }
        if isinstance(payload, dict)
        else set()
    )
    surfaces: set[str] = set()
    for path, surface in KNOWN_MANIFESTS.items():
        if path in paths:
            surfaces.add(surface)
    if ".claude-plugin/marketplace.json" in paths and any(
        re.fullmatch(r"plugins/[^/]+/\.claude-plugin/plugin\.json", path)
        for path in paths
    ):
        surfaces.add("claude-code")
    if any(
        path.endswith("/SKILL.md")
        and not path.startswith(("docs/", "examples/"))
        for path in paths
    ):
        surfaces.add("agent-skills")

    try:
        readme = content_file(
            f"{contribution.owner}/{contribution.repo}", "README.md", default_branch
        )
    except ValidationError:
        readme = ""
    if INSTALL_EVIDENCE_RE.search(readme):
        surfaces.add("documented-install")
    return EcosystemEvidence(tuple(sorted(surfaces)), guard_signals(readme))


def missing_surface_error(contribution: Contribution) -> ValidationError:
    """Name the failure. publish-open-pr-checks.py recognizes this text and explains what to add."""

    return ValidationError(
        f"{contribution.url} does not expose a recognized AI extension surface "
        "such as a plugin manifest, Agent Skill, MCP server, or documented client install"
    )


def validate_ecosystem_entry(
    contribution: Contribution, default_branch: str | None
) -> EcosystemEvidence:
    """Require every new listing to identify a real AI extension surface."""

    if not default_branch:
        raise ValidationError(
            f"{contribution.url} does not expose a safe default branch for ecosystem validation"
        )
    evidence = source_ecosystem_evidence(contribution, default_branch)
    if not evidence.surfaces:
        raise missing_surface_error(contribution)
    marker = re.search(r"<!--\s*platform:\s*([a-z0-9-]+)\s*-->", contribution.description)
    if marker and marker.group(1) == "standalone" and evidence.has_skill and set(evidence.surfaces) <= {
        "agent-skills",
        "documented-install",
    }:
        raise ValidationError(
            f"{contribution.url} exposes an Agent Skills extension; list it under "
            "Community Plugins → Agent Skills with `platform: agent-skills`, not `platform: standalone`"
        )
    return evidence


def inspect_scanner_ci(contribution: Contribution) -> ScannerCiInspection:
    """Detect maintainer scanner CI without treating absence as a hard failure."""

    try:
        files = workflow_files(contribution.owner, contribution.repo)
    except ValidationError as error:
        message = str(error)
        if "not found" in message.lower():
            return ScannerCiInspection(status="not_detected", detail=message)
        return ScannerCiInspection(status="unknown", detail=message)
    except json.JSONDecodeError as error:
        return ScannerCiInspection(status="unknown", detail=str(error))

    scanner_workflows: list[tuple[str, object, list[str]]] = []
    unreadable = False
    for name, text in files:
        try:
            document = parse_workflow_document(name, text)
        except ValidationError:
            unreadable = True
            continue
        references = scanner_steps(document)
        if references:
            scanner_workflows.append((name, document, references))

    maintained_paths = tuple(
        name
        for name, document, _ in scanner_workflows
        if workflow_has_ci_trigger(document)
    )
    if maintained_paths:
        return ScannerCiInspection(status="maintained", workflow_paths=maintained_paths)
    if unreadable:
        return ScannerCiInspection(
            status="unknown",
            detail="workflow contents could not be read reliably",
        )
    return ScannerCiInspection(
        status="not_detected",
        workflow_paths=tuple(name for name, _, _ in scanner_workflows),
    )


def malformed_community_plugin_lines(
    diff: str,
    base_readme: str,
    head_readme: str,
) -> list[str]:
    """Return new Community Plugins bullets that do not match the catalog format.

    Exact lines already present in the base Community Plugins section may appear
    as additions when an existing entry is reordered. They are not new
    submissions and should not be rejected for using a legacy or
    repository-local URL format.
    """

    if not diff:
        return []
    base_lines = base_readme.splitlines()
    base_community_lines = Counter(
        line.strip()
        for number, line in enumerate(base_lines, start=1)
        if current_readme_section(base_lines, number) == "Community Plugins"
        and line.strip().startswith("- [")
    )
    readme_lines = head_readme.splitlines()
    head_community_lines = Counter(
        line.strip()
        for number, line in enumerate(readme_lines, start=1)
        if current_readme_section(readme_lines, number) == "Community Plugins"
        and line.strip().startswith("- [")
    )
    malformed: list[str] = []
    added_line_number = 0
    for line in diff.splitlines():
        if line.startswith("@@"):
            hunk = re.search(r"\+(\d+)", line)
            added_line_number = int(hunk.group(1)) if hunk else 0
            continue
        if line.startswith("+") and not line.startswith("+++"):
            content = line[1:].strip()
            if (
                current_readme_section(readme_lines, added_line_number) == "Community Plugins"
                and content.startswith("- [")
                and head_community_lines[content] > base_community_lines[content]
                and README_ENTRY_RE.match(content) is None
            ):
                malformed.append(content)
            added_line_number += 1
            continue
        if not line.startswith("-"):
            added_line_number += 1
    return malformed


def list_open_pull_requests(repository: str, pull_request_number: int | None) -> list[OpenPullRequest]:
    """Return open pull requests without checking out untrusted fork code."""

    if pull_request_number is not None:
        url = f"https://api.github.com/repos/{repository}/pulls/{pull_request_number}"
        payload = github_json(url)
        payloads = [payload]
    else:
        url = f"https://api.github.com/repos/{repository}/pulls?state=open"
        payloads = github_api_list(url)

    pull_requests: list[OpenPullRequest] = []
    for payload in payloads:
        if not isinstance(payload, dict):
            continue
        # A manually dispatched number can name a closed or merged pull request;
        # skip it so the gate never posts to a pull request that is no longer open.
        if payload.get("state", "open") != "open":
            continue
        number = payload.get("number")
        title = payload.get("title")
        head = payload.get("head")
        base = payload.get("base")
        if not isinstance(number, int) or not isinstance(title, str):
            continue
        if not isinstance(head, dict) or not isinstance(base, dict):
            continue
        head_repository_payload = head.get("repo")
        user_payload = payload.get("user")
        head_ref = head.get("ref")
        head_sha = head.get("sha")
        base_ref = base.get("ref")
        base_sha = base.get("sha")
        if not isinstance(head_repository_payload, dict):
            continue
        head_repository = head_repository_payload.get("full_name")
        if not isinstance(head_repository, str):
            continue
        if not isinstance(head_ref, str) or not isinstance(base_ref, str):
            continue
        if not isinstance(head_sha, str) or not isinstance(base_sha, str):
            continue
        author_login = user_payload.get("login", "") if isinstance(user_payload, dict) else ""
        if not isinstance(author_login, str):
            author_login = ""
        pull_requests.append(
            OpenPullRequest(
                number=number,
                title=title,
                head_repository=head_repository,
                head_ref=head_ref,
                head_sha=head_sha,
                base_ref=base_ref,
                base_sha=base_sha,
                author_login=author_login,
            )
        )
    return pull_requests


def entries_for_open_pull_request(repository: str, pull_request: OpenPullRequest) -> list[Contribution]:
    """Extract new Community Plugin entries from a PR's exact base/head refs."""

    compare_ref = quote(
        f"{pull_request.base_ref}...{pull_request.head_sha}",
        safe="",
    )
    compare_url = f"https://api.github.com/repos/{repository}/compare/{compare_ref}"
    compare_payload = github_json(compare_url)
    if not isinstance(compare_payload, dict):
        raise ValidationError("GitHub returned an invalid merge-base comparison")
    merge_base_commit = compare_payload.get("merge_base_commit")
    if not isinstance(merge_base_commit, dict) or not isinstance(merge_base_commit.get("sha"), str):
        raise ValidationError("GitHub did not return a merge base for this pull request")
    merge_base_sha = merge_base_commit["sha"]

    base_readme = content_file(repository, "README.md", merge_base_sha)
    head_readme = content_file(pull_request.head_repository, "README.md", pull_request.head_sha)
    diff = "".join(
        difflib.unified_diff(
            base_readme.splitlines(keepends=True),
            head_readme.splitlines(keepends=True),
            fromfile="README.md",
            tofile="README.md",
        )
    )
    malformed = malformed_community_plugin_lines(diff, base_readme, head_readme)
    if malformed:
        raise ValidationError(
            "Community Plugins entries must use `- [Name](https://github.com/owner/repo) - description`: "
            + "; ".join(malformed)
        )
    return get_new_readme_entries_from_diff(diff, base_readme, head_readme)


def scan_open_pull_requests(
    repository: str,
    pull_request_number: int | None,
    matrix_output: Path | None,
    report_output: Path | None,
    status_output: Path | None,
) -> int:
    """Validate open PR source repositories and emit a scanner matrix/report."""

    pull_requests = list_open_pull_requests(repository, pull_request_number)
    matrix: list[dict[str, object]] = []
    report_lines = [
        "## Open contribution sweep",
        "",
        f"Repository: `{repository}`",
        f"Open pull requests checked: {len(pull_requests)}",
        "",
    ]
    failures: list[dict[str, object]] = []
    results: list[dict[str, object]] = []

    for pull_request in pull_requests:
        prefix = f"PR #{pull_request.number} — {pull_request.title}"
        try:
            entries = entries_for_open_pull_request(repository, pull_request)
        except ValidationError as error:
            failures.append({"pr_number": pull_request.number, "error": str(error)})
            results.append(
                {
                    "pr_number": pull_request.number,
                    "title": pull_request.title,
                    "head_sha": pull_request.head_sha,
                    "author_login": pull_request.author_login,
                    "state": "failure",
                    "contributions": [],
                    "failure_reasons": [str(error)],
                }
            )
            report_lines.append(f"- **{prefix}: FAIL** — {error}")
            continue

        if not entries:
            results.append(
                {
                    "pr_number": pull_request.number,
                    "title": pull_request.title,
                    "head_sha": pull_request.head_sha,
                    "author_login": pull_request.author_login,
                    "state": "success",
                    "contributions": [],
                    "failure_reasons": [],
                }
            )
            report_lines.append(f"- **{prefix}: PASS** — no new or revised Community Plugins entries")
            continue

        report_lines.append(f"- **{prefix}**")
        scanner_contributions: list[dict[str, object]] = []
        catalog_failures: list[str] = []
        for entry in entries:
            contribution = f"{entry.owner}/{entry.repo}"
            try:
                default_branch = ensure_public_github_repository(entry)
                evidence = validate_ecosystem_entry(entry, default_branch)
            except ValidationError as error:
                catalog_failures.append(str(error))
                report_lines.append(f"  - `{contribution}`: **FAIL** — {error}")
                continue
            inspection = inspect_scanner_ci(entry)
            scanner_contribution = {
                "owner": entry.owner,
                "repo": entry.repo,
                "scanner_ci": inspection.status,
            }
            if default_branch:
                scanner_contribution["default_branch"] = default_branch
            if evidence.guard_signals:
                scanner_contribution["guard_signals"] = list(evidence.guard_signals)
            scanner_contributions.append(scanner_contribution)
            matrix.append(
                {
                    "pr_number": pull_request.number,
                    "owner": entry.owner,
                    "repo": entry.repo,
                }
            )
            report_lines.append(
                f"  - `{contribution}`: scanner CI {inspection.status}; queued for required source scan"
            )

        if catalog_failures:
            failures.extend(
                {"pr_number": pull_request.number, "error": item}
                for item in catalog_failures
            )
        if catalog_failures:
            result_state = "failure"
        elif scanner_contributions:
            result_state = "scan"
        else:
            result_state = "success"
        results.append(
            {
                "pr_number": pull_request.number,
                "title": pull_request.title,
                "head_sha": pull_request.head_sha,
                "author_login": pull_request.author_login,
                "state": result_state,
                "contributions": scanner_contributions,
                "failure_reasons": catalog_failures,
            }
        )

    if not pull_requests:
        report_lines.append("No open pull requests found.")
    elif failures:
        report_lines.extend(
            [
                "",
                f"Catalog validation failures: {len(failures)}",
                "Malformed catalog changes and discovery failures still block merge.",
            ]
        )
    else:
        report_lines.extend(
            [
                "",
                "Catalog validation passed. Centralized source scans must pass before merge.",
            ]
        )

    report = "\n".join(report_lines) + "\n"
    if matrix_output:
        matrix_output.parent.mkdir(parents=True, exist_ok=True)
        matrix_output.write_text(json.dumps(matrix, separators=(",", ":")), encoding="utf-8")
    if report_output:
        report_output.parent.mkdir(parents=True, exist_ok=True)
        report_output.write_text(report, encoding="utf-8")
    if status_output:
        status_output.parent.mkdir(parents=True, exist_ok=True)
        status_output.write_text(
            json.dumps(
                {
                    "has_failures": bool(failures),
                    "failures": failures,
                    "results": results,
                },
                separators=(",", ":"),
            ),
            encoding="utf-8",
        )

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with Path(summary_path).open("a", encoding="utf-8") as summary:
            summary.write(report)

    print(report, end="")
    return 0


def write_matrix(path: Path, entries: list[Contribution]) -> None:
    """Write the scanner job matrix as compact JSON."""

    path.parent.mkdir(parents=True, exist_ok=True)
    matrix = [
        {"owner": entry.owner, "repo": entry.repo}
        for entry in entries
    ]
    path.write_text(json.dumps(matrix, separators=(",", ":")), encoding="utf-8")


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--open-prs",
        action="store_true",
        help="Validate open pull requests through the GitHub API without checking out fork code",
    )
    parser.add_argument(
        "--repository",
        default=os.environ.get("GITHUB_REPOSITORY", ""),
        help="owner/repository to inspect in --open-prs mode",
    )
    parser.add_argument(
        "--pr-number",
        type=int,
        help="Limit --open-prs mode to one pull request",
    )
    parser.add_argument(
        "--base-ref",
        default=os.environ.get("GITHUB_BASE_REF", "origin/main"),
        help="Git ref to compare against (default: GITHUB_BASE_REF or origin/main)",
    )
    parser.add_argument(
        "--matrix-output",
        type=Path,
        help="Write the scanner job matrix JSON to this path",
    )
    parser.add_argument(
        "--report-output",
        type=Path,
        help="Write the open-PR Markdown report to this path",
    )
    parser.add_argument(
        "--status-output",
        type=Path,
        help="Write open-PR validation status JSON to this path",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.open_prs:
        if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repository):
            print("ERROR: --repository must be an owner/repository pair", file=sys.stderr)
            return 1
        return scan_open_pull_requests(
            args.repository,
            args.pr_number,
            args.matrix_output,
            args.report_output,
            args.status_output,
        )

    if not git("rev-parse", "--verify", args.base_ref):
        print(f"ERROR: base ref '{args.base_ref}' is not available", file=sys.stderr)
        return 1

    diff = git("diff", args.base_ref, "--", "README.md")
    base_readme = git("show", f"{args.base_ref}:README.md")
    head_readme = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else ""
    malformed = malformed_community_plugin_lines(diff, base_readme, head_readme)
    if malformed:
        print("ERROR: malformed Community Plugins entries:", file=sys.stderr)
        for line in malformed:
            print(f"  {line}", file=sys.stderr)
        if args.matrix_output:
            write_matrix(args.matrix_output, [])
        return 1

    entries = get_new_readme_entries(args.base_ref)
    if not entries:
        print("No new Community Plugins entries found; contribution checks are complete.")
        if args.matrix_output:
            write_matrix(args.matrix_output, [])
        return 0

    catalog_failures = 0
    for entry in entries:
        print(f"Checking {entry.display_name} ({entry.owner}/{entry.repo})...")
        try:
            default_branch = ensure_public_github_repository(entry)
            validate_ecosystem_entry(entry, default_branch)
        except ValidationError as error:
            catalog_failures += 1
            print(f"  FAIL: {error}", file=sys.stderr)
            continue
        inspection = inspect_scanner_ci(entry)
        print(f"  scanner CI {inspection.status}; queued for required centralized scan")

    if catalog_failures:
        print(
            f"\nContribution validation failed for {catalog_failures} "
            f"entr{'y' if catalog_failures == 1 else 'ies'}.",
            file=sys.stderr,
        )
        if args.matrix_output:
            write_matrix(args.matrix_output, [])
        return 1

    print(
        f"\nAll {len(entries)} contribution entr{'y' if len(entries) == 1 else 'ies'} passed catalog validation."
    )
    if args.matrix_output:
        write_matrix(args.matrix_output, entries)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
