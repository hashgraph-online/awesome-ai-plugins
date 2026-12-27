#!/usr/bin/env python3
"""Reply with the HOL Guard contribution guide when a pull request requests it.

The pull request template has an optional checkbox. Checking it edits the pull
request body, so the workflow runs this script for opened and edited pull
requests. Without PR_NUMBER it sweeps every open pull request, which recovers
requests whose event run failed. Each pull request gets at most one guide.
"""

from __future__ import annotations

import importlib.util
import os
import re
import sys
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "publish_open_pr_checks", Path(__file__).resolve().with_name("publish-open-pr-checks.py")
)
GITHUB = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(GITHUB)

REQUEST_MARKER = "<!-- guard-extension-guide:v1 -->"
COMMENT_MARKER = "<!-- guard-extension-guide-reply:v1 -->"
BOT_LOGIN = "github-actions[bot]"
CHECKED_RE = re.compile(rf"^\s*[-*+]\s+\[[xX]\][^\n]*{re.escape(REQUEST_MARKER)}", re.MULTILINE)
LISTING_RE = re.compile(
    r"\]\(https://github\.com/([A-Za-z0-9][A-Za-z0-9-]{0,38})/([A-Za-z0-9_.-]{1,100}?)(?:\.git)?(?:[/#?][^)\s]*)?\)"
)
MAX_EXTRA_REPOSITORIES = 5
DOCS_URL = "https://github.com/hashgraph-online/hol-guard/blob/main/docs/guard"
MCP_EXAMPLES_URL = "https://github.com/hashgraph-online/hol-guard/tree/main/contributions/mcp-servers"


def guide_requested(body: object) -> bool:
    """Return whether the guide checkbox in a pull request body is checked."""

    return isinstance(body, str) and CHECKED_RE.search(body) is not None


def listed_repositories(files: object) -> list[tuple[str, str]]:
    """Return the repositories a pull request adds to the README, in order."""

    changed: dict[str, list[tuple[str, str]]] = {"+": [], "-": []}
    for item in files if isinstance(files, list) else []:
        if not isinstance(item, dict) or item.get("filename") != "README.md":
            continue
        for line in str(item.get("patch") or "").splitlines():
            entry = LISTING_RE.search(line) if re.match(r"[+-]\s*[-*] \[", line) else None
            if entry and entry.groups() not in changed[line[0]]:
                changed[line[0]].append(entry.groups())
    # A listing that was only moved or reworded appears on both sides.
    return [entry for entry in changed["+"] if entry not in changed["-"]] or changed["+"]


def slug_for(repo: str) -> str:
    """Return a contribution slug derived from a repository name."""

    return re.sub(r"[^a-z0-9]+", "-", repo.lower()).strip("-")[:60].strip("-") or "your-tool"


def guide_comment(author: object, repositories: list[tuple[str, str]]) -> str:
    """Render the guide with commands filled in for the listed repository."""

    mention = f"@{author}, here" if isinstance(author, str) and GITHUB.GITHUB_LOGIN_RE.fullmatch(author) else "Here"
    owner, repo = repositories[0] if repositories else ("YOUR_ORG", "YOUR_REPO")
    slug = slug_for(repo)
    subject = f"[{owner}/{repo}](https://github.com/{owner}/{repo})" if repositories else "your project"
    identity = [
        f"  --slug {slug} \\",
        f"  --publisher {owner.lower()} \\",
        f"  --homepage https://github.com/{owner}/{repo} \\",
        f"  --output {slug}-kit",
        f"hol-guard extensions validate {slug}-kit",
    ]
    extra = repositories[1 : MAX_EXTRA_REPOSITORIES + 1]
    lines = [
        "## 🛡️ Your HOL Guard contribution guide",
        "",
        f"{mention} is the guide you requested for {subject}. It covers an optional HOL Guard profile, which can ask "
        "a user for approval before an AI agent runs a consequential command or tool from your project.",
        "",
    ]
    if extra:
        names = ", ".join(f"`{other_owner}/{other_repo}`" for other_owner, other_repo in extra)
        lines += [f"The commands use the first listing. Repeat them with the matching names for {names}.", ""]
    lines += [
        "A profile applies only to a CLI or an MCP server. If your project has neither, such as a prompt-only skill, "
        "there is nothing to contribute and you can ignore this comment.",
        "",
        "### 1. Install the builder",
        "",
        "```bash",
        "pipx install hol-guard",
        "```",
        "",
        "It works offline from a file you export. It never runs your tool or uploads the file.",
        "",
        "### 2. Generate a kit",
        "",
        "Pick the section that matches your project.",
        "",
        "<details>",
        "<summary><strong>MCP server installed from a package</strong></summary>",
        "",
        "Save your server's complete `tools/list` result as `mcp-tools.json`. Replace `YOUR_PACKAGE` with the "
        "published package name, and `npx` if your server uses another launcher.",
        "",
        "```bash",
        "hol-guard extensions generate --from mcp \\",
        "  --input mcp-tools.json \\",
        "  --launcher npx \\",
        "  --package YOUR_PACKAGE \\",
        *identity,
        "```",
        "",
        "</details>",
        "",
        "<details>",
        "<summary><strong>Hosted MCP server (HTTPS endpoint)</strong></summary>",
        "",
        f"The builder does not generate these. Write `contributions/mcp-servers/mcp.{slug}.json` by hand with "
        '`"kind": "remote-http"` and your endpoint under `launch`. List each tool as `inherit`, `review` or `block`. '
        f"The [MCP contribution guide]({DOCS_URL}/mcp-server-contributions.md) describes every field, and the "
        f"[existing profiles]({MCP_EXAMPLES_URL}) include hosted servers to copy from.",
        "",
        "</details>",
        "",
        "<details>",
        "<summary><strong>CLI</strong></summary>",
        "",
        "Save your command list as `cli-surface.json`, with one entry per command:",
        "",
        "```json",
        '{"schemaVersion": "guard.cli-surface.v1", "commands": [{"path": ["items", "list"]}]}',
        "```",
        "",
        "Replace `YOUR_COMMAND` with the executable name users type.",
        "",
        "```bash",
        "hol-guard extensions generate --from cli \\",
        "  --input cli-surface.json \\",
        "  --executable YOUR_COMMAND \\",
        *identity,
        "```",
        "",
        "</details>",
        "",
        "### 3. Review it and open your pull request",
        "",
        "Check each command or tool against what your code does, then open a pull request in "
        "[hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard). The "
        f"[MCP guide]({DOCS_URL}/mcp-server-contributions.md) and the "
        f"[CLI guide]({DOCS_URL}/extensions/contributing.md) list the files to include and the checks to run. "
        f"The [Extension Builder reference]({DOCS_URL}/extension-builder/README.md) covers every option.",
        "",
        "---",
        "",
        "<sub>This is optional and does not affect your listing review, scan or trust score. "
        "Contributed profiles stay off until a user enables them.</sub>",
        "",
        COMMENT_MARKER,
    ]
    return "\n".join(lines)


def already_sent(comments: list[dict[str, object]]) -> bool:
    """Return whether this workflow already replied; other authors cannot suppress it."""

    return any(
        COMMENT_MARKER in str(comment.get("body") or "")
        and isinstance(comment.get("user"), dict)
        and comment["user"].get("login") == BOT_LOGIN
        for comment in comments
    )


def pages(repository: str, path: str, token: str) -> list[object]:
    """Read every page of a GitHub list endpoint."""

    items: list[object] = []
    page = 1
    while True:
        batch = GITHUB.github_api(repository, f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}", token)
        if not isinstance(batch, list):
            raise RuntimeError(f"GitHub returned an invalid list for {path}")
        items.extend(batch)
        if len(batch) < 100:
            return items
        page += 1


def send_guide(repository: str, pull: dict[str, object], token: str) -> bool:
    """Post the guide when it was requested and not sent before."""

    number = pull.get("number")
    if not isinstance(number, int) or not guide_requested(pull.get("body")):
        return False
    if pull.get("state") == "closed" and not pull.get("merged_at"):
        return False
    if already_sent(GITHUB.list_issue_comments(repository, number, token)):
        print(f"PR #{number}: guide already sent.")
        return False
    author = pull["user"].get("login") if isinstance(pull.get("user"), dict) else None
    repositories = listed_repositories(pages(repository, f"/pulls/{number}/files", token))
    GITHUB.github_api(
        repository, f"/issues/{number}/comments", token,
        method="POST", payload={"body": guide_comment(author, repositories)},
    )
    print(f"PR #{number}: guide sent.")
    return True


def main() -> int:
    repository = os.environ["GITHUB_REPOSITORY"]
    token = os.environ["GITHUB_TOKEN"]
    number = os.environ.get("PR_NUMBER", "").strip()
    if number:
        if not number.isdecimal():
            print("PR_NUMBER must be a number.", file=sys.stderr)
            return 2
        # Read the current body; the event payload may be older than a later edit.
        pulls = [GITHUB.github_api(repository, f"/pulls/{number}", token)]
    else:
        pulls = pages(repository, "/pulls?state=open", token)
    failed = False
    for pull in pulls:
        try:
            send_guide(repository, pull, token)
        except RuntimeError as error:
            failed = True
            print(f"PR #{pull.get('number')}: {error}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
