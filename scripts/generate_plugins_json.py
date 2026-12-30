#!/usr/bin/env python3
"""Regenerate compatibility metadata from README.

Usage:
    python3 scripts/generate_plugins_json.py

This script keeps artifacts aligned:
- plugins.json for compatibility
- .agents/plugins/marketplace.json for AI assistant marketplace installs
"""

from __future__ import annotations

import datetime
import argparse
import http.client
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

README = Path(__file__).parent.parent / "README.md"
OUTPUT = Path(__file__).parent.parent / "plugins.json"
MARKETPLACE_OUTPUT = Path(__file__).parent.parent / ".agents" / "plugins" / "marketplace.json"
CODEX_PLUGINS_JSON_URL = "https://raw.githubusercontent.com/hashgraph-online/awesome-codex-plugins/main/plugins.json"
GROK_PLUGINS_JSON_URL = "https://raw.githubusercontent.com/hashgraph-online/awesome-grok-plugins/main/plugins.json"
PINNED_PLUGIN_REPO = "hashgraph-online/registry-broker-codex-plugin"

# Candidate manifest paths inside a plugin repo, in priority order. The first
# template that resolves to an HTTP 200 wins. Some upstream entries (e.g.
# apple-productivity-mcp, yandex-direct-for-all) keep their manifest under
# `plugins/<name>/.codex-plugin/` rather than the repo root. The Claude Code
# manifest is probed last on purpose: many repos ship both, and a repo that
# already resolves a Codex layout keeps that detected compatibility label.
INSTALL_PATH_CANDIDATES = (
    ".codex-plugin/plugin.json",
    "plugins/{repo}/.codex-plugin/plugin.json",
    ".codex/plugin.json",
    ".claude-plugin/plugin.json",
)
HERDR_MANIFEST_PATH_CANDIDATES = ("herdr-plugin.toml",)
KIMI_MANIFEST_PATH_CANDIDATES = (
    "kimi.plugin.json",
    ".kimi-plugin/plugin.json",
    "plugin.json",
)
GROK_MANIFEST_PATH_CANDIDATES = (".grok-plugin/plugin.json",)
INSTALL_URL_PROBE_TIMEOUT = 6.0
DEEPSEEK_HARNESS_PLATFORM = "deepseek-harness"
GROK_PLATFORM = "grok"
KIMI_PLATFORM = "kimi"
MCP_PLATFORM = "mcp"
AGENT_SKILLS_PLATFORM = "agent-skills"
OPENCODE_PLATFORM = "opencode"
HERDR_PLATFORM = "herdr"

# `## Community Plugins` subsections such as `Development & Workflow` mix
# platforms, so the heading cannot classify their entries. Derive the platform
# from whichever manifest the probe actually resolved instead.
MANIFEST_PLATFORMS = {
    ".codex-plugin/plugin.json": "codex",
    ".codex/plugin.json": "codex",
    ".claude-plugin/plugin.json": "claude-code",
}

# Explicit platform sections use their own manifest paths. General community
# entries have no client-specific install target unless a supported manifest
# is actually found in the source repository.
PLATFORM_MANIFEST_PATHS = {
    "codex": ".codex-plugin/plugin.json",
    "claude-code": ".claude-plugin/plugin.json",
    GROK_PLATFORM: ".grok-plugin/plugin.json",
    KIMI_PLATFORM: "kimi.plugin.json",
    HERDR_PLATFORM: "herdr-plugin.toml",
}

# Community entries live under one README section. Keep the platform attached
# to each subsection so native Agent Skills, Grok, Kimi, and DeepSeek Harness
# entries are not misclassified as Codex plugins merely because catalogs share
# one section.
COMMUNITY_CATEGORY_PLATFORMS = {
    "Codex Plugins": "codex",
    "OpenAI Codex Plugins": "codex",
    "Agent Skills": AGENT_SKILLS_PLATFORM,
    "Grok Plugins": GROK_PLATFORM,
    "Kimi Plugins": KIMI_PLATFORM,
    "DeepSeek Harness Plugins": DEEPSEEK_HARNESS_PLATFORM,
    "OpenCode Plugins": OPENCODE_PLATFORM,
    "Herdr Plugins": HERDR_PLATFORM,
}


def probe_install_url(
    owner: str,
    repo: str,
    candidates: tuple[str, ...] = INSTALL_PATH_CANDIDATES,
) -> str | None:
    """Return the first GitHub raw URL that resolves for a plugin manifest.

    Used for README-only additions so non-root manifest layouts don't end up
    with broken `install_url` values in the generated artifacts. Returns None
    on network errors or when no candidate exists; callers must not invent a
    client-specific install target when the manifest cannot be verified.
    """
    for template in candidates:
        path = template.format(repo=repo)
        url = (
            f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{path}"
        )
        req = urllib.request.Request(url, method="HEAD")
        try:
            with urllib.request.urlopen(req, timeout=INSTALL_URL_PROBE_TIMEOUT) as resp:
                if 200 <= resp.status < 300:
                    return url
        except urllib.error.HTTPError:
            continue
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            # One broken candidate must not hide a valid manifest at another
            # supported location. Return only a URL whose HEAD actually passed.
            continue
    return None


CLAUDE_MARKETPLACE_PATH = ".claude-plugin/marketplace.json"
CLAUDE_MANIFEST_PATH = ".claude-plugin/plugin.json"
CLAUDE_MARKETPLACE_MAX_BYTES = 1024 * 1024


def probe_claude_marketplace(
    owner: str, repo: str, name: str, *, require_named_match: bool = False
) -> tuple[bool, str | None]:
    """Resolve a Claude Code plugin listed in the repo's root marketplace.

    A Claude Code marketplace repo keeps `.claude-plugin/marketplace.json` at
    the root and each plugin's manifest under the plugin's own directory, so
    the root manifest probe finds nothing. Read the marketplace, pick the
    plugin named like the README entry (or its only plugin), and resolve that
    plugin's manifest when its `source` is a path inside the repo and the
    manifest exists.

    Returns `(found, url)`: whether the repo has a root marketplace, and the
    raw URL of the plugin's manifest when it resolves. A marketplace that is
    found but does not resolve to exactly one manifest gives `(True, None)`;
    its repo has no root plugin manifest, so there is no install target.
    """
    base = f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD"
    try:
        with urllib.request.urlopen(
            f"{base}/{CLAUDE_MARKETPLACE_PATH}", timeout=INSTALL_URL_PROBE_TIMEOUT
        ) as resp:
            payload = resp.read(CLAUDE_MARKETPLACE_MAX_BYTES + 1)
    except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
        # A malformed/truncated upstream HTTP response must not abort generation
        # for unrelated repos or count as a verified marketplace manifest.
        return False, None
    try:
        if len(payload) > CLAUDE_MARKETPLACE_MAX_BYTES:
            return True, None
        marketplace = json.loads(payload.decode("utf-8"))
    except (ValueError, RecursionError):
        # Even a byte-bounded JSON body may exceed the decoder's nesting
        # limit. Treat malformed source metadata as unresolved, not fatal
        # to generation of unrelated catalog entries.
        return True, None

    entries = marketplace.get("plugins") if isinstance(marketplace, dict) else None
    if not isinstance(entries, list):
        return True, None
    original_entry_count = len(entries)
    entries = [e for e in entries if isinstance(e, dict)]
    # Prefer an exact source name. Human-readable README labels such as
    # "Codebase Mapper" must also resolve the source slug "codebase-mapper"
    # when (and only when) the normalized marketplace match is unambiguous.
    raw_target = name.strip().casefold()
    named = [
        e for e in entries
        if isinstance(e.get("name"), str)
        and e["name"].strip().casefold() == raw_target
    ]
    if not named:
        slug_target = re.sub(r"[\s_-]+", "-", raw_target)
        named = [
            e for e in entries
            if isinstance(e.get("name"), str)
            and re.sub(r"[\s_-]+", "-", e["name"].strip().casefold()) == slug_target
        ]
    if len(named) == 1:
        entry = named[0]
    elif original_entry_count == 1 and len(entries) == 1 and not require_named_match:
        # Legacy single-plugin marketplace aliases may use a README label.
        # A second entry for an already-listed repository must match its real
        # source name, not acquire an arbitrary alias via this fallback.
        entry = entries[0]
    else:
        return True, None

    # Only a directory inside this repo; remote sources (objects, URLs) have
    # their own manifests elsewhere.
    source = entry.get("source")
    if not isinstance(source, str) or not source.strip() or "://" in source:
        return True, None
    # Absolute paths and Windows-style separators are not a source directory
    # inside the marketplace repository. Do not silently convert them into
    # apparently valid raw.githubusercontent.com install targets.
    if source.startswith("/") or "\\" in source or ":" in source:
        return True, None
    # Untrusted marketplace JSON can contain control bytes which a later HTTP
    # request rejects as an invalid URL, aborting the entire catalog build.
    # JSON also permits escaped unpaired UTF-16 surrogates; urllib's UTF-8
    # path encoder raises UnicodeEncodeError before issuing an HTTP request.
    if any(
        ord(char) < 0x20 or ord(char) == 0x7F
        or 0xD800 <= ord(char) <= 0xDFFF
        for char in source
    ):
        return True, None
    # Marketplace source directories must be literal repository-relative paths.
    # Percent-encoded bytes can be decoded by an intermediary after the
    # traversal check, changing which plugin manifest the URL resolves to.
    if re.search(r"%[0-9a-fA-F]{2}", source):
        return True, None
    # These URL delimiters are not literal directory separators. Including
    # either in an unquoted raw GitHub URL can select a different resource
    # from the nested manifest claimed by the marketplace entry.
    if "?" in source or "#" in source:
        return True, None
    parts = [part for part in source.split("/") if part not in {"", "."}]
    if any(part == ".." for part in parts):
        return True, None

    manifest_path = "/".join([*parts, CLAUDE_MANIFEST_PATH])
    # Quote literal non-ASCII and space characters in legitimate source folder
    # names. Without this, Request(url) may throw before the probe's exception
    # handler, aborting generation for every other plugin in the catalog.
    url = f"{base}/{urllib.parse.quote(manifest_path, safe='/')}"
    req = urllib.request.Request(url, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=INSTALL_URL_PROBE_TIMEOUT) as resp:
            if 200 <= resp.status < 300:
                return True, url
    except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
        # Broken HTTP status lines during a nested manifest HEAD are source
        # misses, not a reason to abort unrelated marketplace generation.
        pass
    return True, None


def normalize_repo_key(plugin: dict) -> str:
    owner = str(plugin.get("owner", "")).strip().rstrip("/").lower()
    repo = str(plugin.get("repo", "")).strip().rstrip("/").removesuffix(".git").lower()
    if owner and repo:
        return f"{owner}/{repo}"

    url = str(plugin.get("url", "")).strip().rstrip("/")
    match = re.match(r"https://github\.com/([^/]+)/([^/#?]+)", url)
    if match:
        return f"{match.group(1).lower()}/{match.group(2).removesuffix('.git').lower()}"

    return ""


def sort_plugins(plugins: list[dict]) -> list[dict]:
    """Keep HOL Registry Broker first, preserve upstream order for the rest."""
    return [
        plugin
        for _, plugin in sorted(
            enumerate(plugins),
            key=lambda item: (
                normalize_repo_key(item[1]) != PINNED_PLUGIN_REPO,
                item[0],
            ),
        )
    ]


GITHUB_HOST_SUFFIXES = (
    ".github.com",
    ".githubusercontent.com",
    ".github.io",
)
LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}
NON_COMMERCIAL_REFERENCE_HOSTS = (
    "npmjs.com",
    "pypi.org",
    "crates.io",
    "docs.rs",
    "arxiv.org",
    "wikipedia.org",
    "ietf.org",
    "w3.org",
    "schema.org",
    "json-schema.org",
    "opensource.org",
    "spdx.org",
    "modelcontextprotocol.io",
)
DESCRIPTION_URL_RE = re.compile(r"https?://[^\s<>()\"'`\]]+", re.IGNORECASE)
COMMERCIAL_CUE_RE = re.compile(
    r"\b(?:"
    r"saas|commercial|enterprise|freemium|pricing|billing|invoicing|subscription|"
    r"license\s+key|api\s+key|oauth\s*2(?:\.\d+)?|"
    r"(?:hosted|remote|managed|cloud)\s+(?:mcp|server|streamable\s+http|sse|platform|service|api|analytics|backend|workspace|console|dashboard)|"
    r"streamable\s+http\s+server|remote\s+streamable\s+http|"
    r"(?:paid|pro|team|business)\s+(?:plan|tier|workspace|account|subscription)|"
    r"(?:workspace|tenant|organization)\s+(?:api\s+key|policies|policy)|"
    r"crm|erp|ad\s+platform|advertising\s+platform|payment\s+gateway"
    r")\b",
    re.IGNORECASE,
)


def _host_matches_domain(host: str, domain: str) -> bool:
    return host == domain or host.endswith(f".{domain}")


def normalize_non_github_homepage(raw: object) -> str | None:
    """Return a clean http(s) URL when `raw` points outside GitHub, else None."""
    if not isinstance(raw, str):
        return None
    candidate = raw.strip().rstrip(".,;:!?")
    if not candidate:
        return None
    parsed = urllib.parse.urlsplit(candidate)
    if parsed.scheme.lower() not in {"http", "https"}:
        return None
    host = (parsed.hostname or "").strip(".").lower()
    if not host or host in LOCAL_HOSTS or host == "github.com":
        return None
    if any(host.endswith(suffix) for suffix in GITHUB_HOST_SUFFIXES):
        return None
    return candidate


def is_commercial_candidate(entry: dict) -> bool:
    """Deterministically classify whether a plugin entry looks commercial/hosted.

    Uses only offline metadata already present in the README or catalog record:
    an external non-GitHub homepage URL, an external non-reference product URL
    in the description, or commercial/SaaS/hosted-MCP/API/platform/enterprise
    cues in the name, description, or category.
    """
    if not isinstance(entry, dict):
        return False

    if normalize_non_github_homepage(entry.get("homepage")):
        return True

    description = entry.get("description")
    if isinstance(description, str) and description:
        for match in DESCRIPTION_URL_RE.findall(description):
            external = normalize_non_github_homepage(match)
            if not external:
                continue
            host = (urllib.parse.urlsplit(external).hostname or "").strip(".").lower()
            if not any(_host_matches_domain(host, ref) for ref in NON_COMMERCIAL_REFERENCE_HOSTS):
                return True

    text = " ".join(
        str(entry.get(field, "")).strip()
        for field in ("name", "description", "category")
        if entry.get(field)
    )
    return bool(text and COMMERCIAL_CUE_RE.search(text))


def normalize_plugin(plugin: dict) -> dict:
    """Normalize upstream records for the multi-ecosystem registry feed."""
    entry = dict(plugin)
    entry["source"] = "awesome-ai-plugins"

    # Preserve source-catalog identity where it is explicit. An AI community
    # listing does not imply that the project targets Codex.
    upstream_source = str(plugin.get("source", "")).strip()
    if not entry.get("platform"):
        if upstream_source == "awesome-grok-plugins":
            entry["platform"] = GROK_PLATFORM
        elif upstream_source == "awesome-codex-plugins":
            entry["platform"] = "codex"

    ecosystems = entry.get("ecosystems")
    if not isinstance(ecosystems, list) or not ecosystems:
        if entry.get("platform"):
            entry["ecosystems"] = [entry["platform"]]
        else:
            entry.pop("ecosystems", None)

    homepage = normalize_non_github_homepage(entry.get("homepage"))
    if homepage:
        entry["homepage"] = homepage
    else:
        entry.pop("homepage", None)

    entry["commercial_candidate"] = is_commercial_candidate(entry)

    if normalize_repo_key(entry) == PINNED_PLUGIN_REPO:
        entry["featured"] = True

    return entry


def load_codex_plugins() -> list[dict]:
    """Load the current Codex plugin catalog used as the AI plugin seed."""
    with urllib.request.urlopen(CODEX_PLUGINS_JSON_URL, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError(f"Upstream returned {response.status}")
        payload = json.loads(response.read().decode("utf-8"))

    if not isinstance(payload, dict):
        return []

    plugins = payload.get("plugins", [])
    if not isinstance(plugins, list):
        return []

    normalized = []
    for plugin in plugins:
        if not isinstance(plugin, dict):
            continue
        entry = dict(plugin)
        entry.setdefault("platform", "codex")
        normalized.append(normalize_plugin(entry))

    return sort_plugins(normalized)


def load_grok_plugins() -> list[dict]:
    """Load the current Grok plugin catalog."""
    try:
        with urllib.request.urlopen(GROK_PLUGINS_JSON_URL, timeout=30) as response:
            if response.status != 200:
                return []
            payload = json.loads(response.read().decode("utf-8"))
    except Exception:
        return []

    if not isinstance(payload, dict):
        return []

    plugins = payload.get("plugins", [])
    if not isinstance(plugins, list):
        return []

    normalized = [
        normalize_plugin(plugin)
        for plugin in plugins
        if isinstance(plugin, dict)
    ]

    return sort_plugins(normalized)


def marketplace_entry(plugin: dict) -> dict:
    """Build a portable marketplace entry without local plugin clones."""
    name = str(plugin.get("name", "")).strip()
    entry = {
        "name": name,
        "displayName": name,
        "description": plugin.get("description", ""),
        "category": plugin.get("category", ""),
        "source": "awesome-ai-plugins",
    }

    platform = str(plugin.get("platform", "")).strip()
    if platform:
        entry["platform"] = platform
    ecosystems = plugin.get("ecosystems")
    if isinstance(ecosystems, list) and ecosystems:
        entry["ecosystems"] = ecosystems
    elif platform:
        entry["ecosystems"] = [platform]

    for key in ("owner", "repo", "url", "install_url", "installation_url"):
        value = str(plugin.get(key, "")).strip()
        if value:
            entry[key] = value

    homepage = normalize_non_github_homepage(plugin.get("homepage"))
    if homepage:
        entry["homepage"] = homepage

    entry["commercial_candidate"] = (
        plugin["commercial_candidate"]
        if isinstance(plugin.get("commercial_candidate"), bool)
        else is_commercial_candidate(plugin)
    )

    if plugin.get("featured") is True:
        entry["featured"] = True

    return entry


PLATFORM_SECTIONS = {
    "OpenAI Codex Plugins": "codex",
    "Claude Code Plugins": "claude-code",
    "OpenCode Plugins": "opencode",
    "Google Gemini CLI Plugins": "gemini-cli",
    "MCP Servers (Cross-Platform)": "mcp",
    "Grok Plugins": GROK_PLATFORM,
    "Kimi Plugins": KIMI_PLATFORM,
    "DeepSeek Harness Plugins": DEEPSEEK_HARNESS_PLATFORM,
    # Community Plugins contains both platform-specific and ecosystem-neutral
    # entries. Its subsection, an actual manifest, or explicit metadata must
    # identify a client platform; the shared heading does not imply Codex.
    "Community Plugins": None,
}


def parse_plugins(readme_path: Path) -> list[dict]:
    """Parse plugin entries from README by platform section.

    Recognized `## ...` headings (see PLATFORM_SECTIONS) put the parser into
    a plugin-collecting state. Any other `## ...` heading (Plugin Development,
    Guides & Articles, Related Projects, etc.) clears that state so their
    GitHub links are not misread as marketplace plugins.
    """
    content = readme_path.read_text(encoding="utf-8")

    plugins: list[dict] = []
    current_platform: str | None = None
    current_section = ""
    current_category = ""

    h2_re = re.compile(r"^##\s+(.+?)\s*$")
    h3_re = re.compile(r"^###\s+(.+?)\s*$")
    item_re = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\)\s*[-–—]\s*(.+)")

    for line in content.split("\n"):
        h2 = h2_re.match(line)
        if h2:
            current_section = h2.group(1).strip()
            current_platform = PLATFORM_SECTIONS.get(current_section)
            current_category = ""
            continue

        h3 = h3_re.match(line.strip())
        if h3:
            current_category = h3.group(1).strip()
            if current_section == "Community Plugins":
                current_platform = COMMUNITY_CATEGORY_PLATFORMS.get(current_category)
            continue

        item = item_re.match(line.strip())
        if not item or (not current_platform and current_section != "Community Plugins"):
            continue

        name = item.group(1)
        url = item.group(2).strip()
        desc = item.group(3)
        standalone = desc.endswith(" <!-- platform: standalone -->")
        if standalone:
            desc = desc.removesuffix(" <!-- platform: standalone -->")
        desc = desc.rstrip(".")
        entry_platform = "standalone" if standalone else current_platform

        # github.com URLs only; relative paths (./plugins/...) are skipped.
        owner_match = re.match(
            r"https://github\.com/([^/]+)/([^/#?]+)",
            url.rstrip("/"),
        )
        if not owner_match:
            continue
        owner = owner_match.group(1)
        repo = owner_match.group(2).removesuffix(".git")

        # An explicit description prefix keeps native MCP servers in topical
        # categories without claiming they are client-specific plugin bundles.
        platform = MCP_PLATFORM if desc.startswith("MCP server: ") else entry_platform

        plugin = {
            "name": name,
            "url": url,
            "owner": owner,
            "repo": repo,
            "description": desc,
            "category": current_category,
            "source": "awesome-ai-plugins",
        }
        if platform:
            plugin["platform"] = platform
        manifest_path = PLATFORM_MANIFEST_PATHS.get(platform)
        if platform in {MCP_PLATFORM, AGENT_SKILLS_PLATFORM, OPENCODE_PLATFORM, HERDR_PLATFORM}:
            # Native MCP, Agent Skills, and OpenCode entries link to their
            # source instructions, not a client-specific plugin manifest.
            plugin["installation_url"] = f"https://github.com/{owner}/{repo}#readme"
        elif manifest_path:
            plugin["install_url"] = (
                "https://raw.githubusercontent.com/"
                f"{owner}/{repo}/HEAD/{manifest_path}"
            )
        elif platform in {DEEPSEEK_HARNESS_PLATFORM, "standalone"}:
            pass
        else:
            plugin["installation_url"] = f"https://github.com/{owner}/{repo}#readme"
        plugin["commercial_candidate"] = is_commercial_candidate(plugin)
        plugins.append(plugin)

    return sort_plugins(plugins)


def merge_readme_additions(
    upstream: list[dict], readme_path: Path, *, resolve_install_urls: bool = True
) -> tuple[list[dict], int]:
    """Append README plugin entries not already present in `upstream`.

    The upstream Codex catalog is the primary source. Plugins added directly
    to this repo's README (without a corresponding submission upstream) would
    otherwise never reach plugins.json or marketplace.json. This merges them
    in, deduplicated by owner/repo except for separately named, verified
    Claude Code marketplace plugins from one repository. Named bundles must
    resolve to distinct real manifests; a second README line alone is not
    proof of a second installable plugin.
    """
    seen = {key for key in (normalize_repo_key(p) for p in upstream) if key}
    additions: list[dict] = []
    readme_plugins = parse_plugins(readme_path)
    readme_repo_counts: dict[str, int] = {}
    for item in readme_plugins:
        repo_key = normalize_repo_key(item)
        if repo_key:
            readme_repo_counts[repo_key] = readme_repo_counts.get(repo_key, 0) + 1
    for plugin in readme_plugins:
        key = normalize_repo_key(plugin)
        if not key:
            continue
        named_key = (key, str(plugin.get("name", "")).strip().casefold())

        if key in seen:
            # A Claude marketplace can contain distinct installable plugins
            # even when all entries link to the same GitHub repository root.
            # Add another only after its unique nested manifest resolves.
            # An upstream Codex entry and a distinct Claude marketplace plugin
            # may legitimately have the same name and repository. Suppress a
            # same-name duplicate only when an existing entry already represents
            # the Claude runtime. Distinct manifest URLs are checked below.
            already_claude_named = any(
                normalize_repo_key(existing) == key
                and str(existing.get("name", "")).strip().casefold() == named_key[1]
                and (
                    existing.get("platform") == "claude-code"
                    or "claude-code" in (existing.get("ecosystems") or [])
                )
                for existing in (*upstream, *additions)
            )
            if (
                resolve_install_urls
                and not already_claude_named
                and plugin.get("platform") in (None, "claude-code")
            ):
                found, manifest_url = probe_claude_marketplace(
                    plugin["owner"], plugin["repo"], plugin["name"],
                    require_named_match=True,
                )
                if found and manifest_url and not any(
                    normalize_repo_key(existing) == key
                    and existing.get("install_url") == manifest_url
                    for existing in (*upstream, *additions)
                ):
                    plugin["install_url"] = manifest_url
                    plugin.pop("installation_url", None)
                    plugin["platform"] = "claude-code"
                    plugin["ecosystems"] = ["claude-code"]
                    additions.append(normalize_plugin(plugin))
                    continue
            # A repository can support multiple runtimes. Preserve a native
            # runtime contribution when the same repository already exists in
            # an upstream or earlier README catalog entry.
            if plugin.get("platform") in {
                DEEPSEEK_HARNESS_PLATFORM,
                GROK_PLATFORM,
                KIMI_PLATFORM,
                MCP_PLATFORM,
                AGENT_SKILLS_PLATFORM,
                OPENCODE_PLATFORM,
                HERDR_PLATFORM,
            }:
                platform = plugin["platform"]
                matches = [
                    existing for existing in (*upstream, *additions)
                    if normalize_repo_key(existing) == key
                ]
                # When one repository has several distinct Claude bundles, a
                # native MCP/skills entry must not inherit an arbitrary Claude
                # bundle's install URL and identity. Prefer the same runtime
                # or a unique same-name bundle; otherwise retain a separate
                # native entry with its own installation documentation.
                preferred = next((
                    existing for existing in matches
                    if existing.get("platform") == platform
                    or (
                        isinstance(existing.get("ecosystems"), list)
                        and platform in existing["ecosystems"]
                    )
                ), None)
                if preferred is None:
                    same_name = [
                        existing for existing in matches
                        if str(existing.get("name", "")).strip().casefold() == named_key[1]
                    ]
                    if len(same_name) == 1:
                        preferred = same_name[0]
                    elif len(matches) == 1 and not (
                        matches[0].get("platform") == "claude-code"
                        or "claude-code" in (matches[0].get("ecosystems") or [])
                    ):
                        # A native MCP/Skill listing is not the only Claude
                        # bundle from this repo merely because it shares the
                        # repository URL. Preserve its separate identity.
                        preferred = matches[0]
                if preferred is None:
                    additions.append(normalize_plugin(plugin))
                    continue

                ecosystems = preferred.get("ecosystems")
                if not isinstance(ecosystems, list) or not ecosystems:
                    existing_platform = preferred.get("platform")
                    ecosystems = [existing_platform] if existing_platform else []
                    preferred["ecosystems"] = ecosystems
                if not preferred.get("platform"):
                    preferred["platform"] = platform
                if platform not in ecosystems:
                    ecosystems.append(platform)
                if platform in {MCP_PLATFORM, AGENT_SKILLS_PLATFORM}:
                    preferred["installation_url"] = plugin["installation_url"]
            continue

        seen.add(key)

        if plugin.get("platform") in {MCP_PLATFORM, AGENT_SKILLS_PLATFORM}:
            additions.append(normalize_plugin(plugin))
            continue

        if plugin.get("platform") == HERDR_PLATFORM:
            probed = probe_install_url(
                plugin["owner"],
                plugin["repo"],
                HERDR_MANIFEST_PATH_CANDIDATES,
            )
            if probed:
                plugin["install_url"] = probed
                plugin.pop("installation_url", None)
            additions.append(normalize_plugin(plugin))
            continue

        if not resolve_install_urls:
            additions.append(normalize_plugin(plugin))
            continue

        if plugin.get("platform") in {DEEPSEEK_HARNESS_PLATFORM, "standalone", OPENCODE_PLATFORM}:
            # Native runtimes resolve repository sources through their own
            # installers/manifests; never probe or substitute a Codex path.
            plugin.pop("install_url", None)
            additions.append(normalize_plugin(plugin))
            continue

        if plugin.get("platform") == KIMI_PLATFORM:
            probed = probe_install_url(
                plugin["owner"],
                plugin["repo"],
                KIMI_MANIFEST_PATH_CANDIDATES,
            )
            if probed:
                plugin["install_url"] = probed
            additions.append(normalize_plugin(plugin))
            continue

        if plugin.get("platform") == GROK_PLATFORM:
            probed = probe_install_url(
                plugin["owner"],
                plugin["repo"],
                GROK_MANIFEST_PATH_CANDIDATES,
            )
            if probed:
                plugin["install_url"] = probed
            else:
                plugin.pop("install_url", None)
            additions.append(normalize_plugin(plugin))
            continue

        if (
            resolve_install_urls
            and readme_repo_counts.get(key, 0) > 1
            and plugin.get("platform") in (None, "claude-code")
        ):
            # A shared repo can also expose an unrelated root manifest.
            # Resolve the named nested marketplace bundle *before* a generic
            # root HEAD probe assigns that manifest to the first README row.
            marketplace_found, named_url = probe_claude_marketplace(
                plugin["owner"], plugin["repo"], plugin["name"],
                require_named_match=True,
            )
            # Every entry of a multi-listing repository needs its own
            # independently identified source manifest. A failed marketplace
            # request is not permission to assign the generic root manifest
            # to the first arbitrary README row.
            if not marketplace_found or not named_url:
                continue
            plugin["install_url"] = named_url
            plugin.pop("installation_url", None)
            plugin["platform"] = "claude-code"
            plugin["ecosystems"] = ["claude-code"]
            additions.append(normalize_plugin(plugin))
            continue

        probed = probe_install_url(plugin["owner"], plugin["repo"])
        if not probed:
            marketplace_found, probed = probe_claude_marketplace(
                plugin["owner"], plugin["repo"], plugin["name"]
            )
            if marketplace_found and not probed:
                # A Claude Code marketplace whose plugin can't be resolved:
                # any default manifest path would 404 or name another bundle.
                plugin.pop("install_url", None)
                plugin["platform"] = "claude-code"
                plugin["ecosystems"] = ["claude-code"]
                additions.append(normalize_plugin(plugin))
                continue
        if probed:
            plugin["install_url"] = probed
            plugin.pop("installation_url", None)
            for manifest_path, platform in MANIFEST_PLATFORMS.items():
                if probed.endswith(manifest_path):
                    plugin["platform"] = platform
                    plugin["ecosystems"] = [platform]
                    break
        # If no supported manifest resolves, the general listing remains
        # ecosystem-neutral and keeps its source README link only.

        additions.append(normalize_plugin(plugin))
    return upstream + additions, len(additions)


def generate_plugins_json(plugins: list[dict]) -> dict:
    """Generate plugins.json compatibility output."""
    platforms = {}
    for p in plugins:
        plat = p.get("platform")
        if not plat:
            continue
        if plat not in platforms:
            platforms[plat] = []
        platforms[plat].append(p)
    
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "name": "awesome-ai-plugins",
        "version": "1.0.0",
        "last_updated": datetime.date.today().isoformat(),
        "total": len(plugins),
        "platforms": list(platforms.keys()),
        "plugins": plugins,
    }


def generate_marketplace_json(plugins: list[dict]) -> dict:
    """Generate marketplace.json for AI assistant marketplace installs."""
    return {
        "schema_version": "1.0",
        "source": "awesome-ai-plugins",
        # Keep regeneration deterministic within a day. A wall-clock
        # timestamp would make the sync workflow commit on every run and
        # retrigger itself indefinitely.
        "last_updated": datetime.date.today().isoformat(),
        "plugins": plugins,
    }


def main(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(description="Generate plugin registry feeds from the README and upstream catalogs.")
    parser.add_argument("--output-dir", type=Path, help="write both feeds beneath this directory")
    parser.add_argument("--offline", action="store_true", help="use only README entries; make no network requests")
    parser.add_argument("--check", action="store_true", help="compare generated feeds with files and do not write")
    parser.add_argument(
        "--require-upstreams", action="store_true",
        help="fail closed if the Codex or Grok registry cannot supply a nonempty feed",
    )
    # A library caller should not inherit the host process's arguments.
    # The executable entry point passes its CLI arguments explicitly.
    args = parser.parse_args([] if argv is None else argv)
    if args.offline and args.require_upstreams:
        parser.error("--require-upstreams cannot be combined with --offline")
    if args.offline:
        plugins = parse_plugins(README)
    else:
        print(f"Reading upstream: {CODEX_PLUGINS_JSON_URL}")
        try:
            plugins = load_codex_plugins()
        except Exception as exc:
            if args.require_upstreams:
                raise RuntimeError(f"Codex upstream feed unavailable: {exc}") from exc
            print(f"Upstream feed unavailable, falling back to README: {exc}")
            plugins = parse_plugins(README)
    if args.require_upstreams and not plugins:
        raise RuntimeError("Codex upstream feed is empty; refusing to rewrite published catalogs")
    print(f"Found {len(plugins)} plugins from {'README' if args.offline else 'upstream catalog'}")

    # Merge Grok plugins from awesome-grok-plugins upstream
    grok_plugins = [] if args.offline else load_grok_plugins()
    if args.require_upstreams and not grok_plugins:
        raise RuntimeError("Grok upstream feed is unavailable or empty; refusing to rewrite published catalogs")
    if grok_plugins:
        print(f"Found {len(grok_plugins)} plugins from grok upstream catalog")
        # A repository can contain several independent plugin bundles.
        # Do not attach Grok support to the first unrelated Claude/Codex
        # bundle just because every entry shares one GitHub repository URL.
        existing_keys = {normalize_repo_key(p) for p in plugins}
        for gp in grok_plugins:
            key = normalize_repo_key(gp)
            if not key or key not in existing_keys:
                plugins.append(gp)
                if key:
                    existing_keys.add(key)
                continue
            matches = [p for p in plugins if normalize_repo_key(p) == key]
            named = [
                p for p in matches
                if str(p.get("name", "")).strip().casefold()
                == str(gp.get("name", "")).strip().casefold()
            ]
            if len(named) == 1:
                target = named[0]
            else:
                # A shared repository does not prove the Grok entry is the
                # same installable plugin as an existing Claude/Codex entry.
                # Even a single existing bundle must match by source name
                # before it inherits another runtime's ecosystem flag.
                plugins.append(gp)
                continue
            ecosystems = target.get("ecosystems")
            if not isinstance(ecosystems, list):
                ecosystems = []
            if GROK_PLATFORM not in ecosystems:
                ecosystems.append(GROK_PLATFORM)
                target["ecosystems"] = ecosystems
        print(f"Total after grok merge: {len(plugins)}")
    elif args.offline:
        print("Offline mode skips the Grok upstream catalog")
    else:
        print("No grok plugins found upstream (repo may be empty or unavailable)")

    plugins, added = merge_readme_additions(plugins, README, resolve_install_urls=not args.offline)
    if added:
        print(f"Merged {added} README-only addition(s) from {README.name}")
    print(f"Total plugins after merge: {len(plugins)}")

    if not plugins:
        raise SystemExit("No plugins found; refusing to write empty registry feeds")
    
    # Build both outputs before writing so an empty or invalid feed never
    # truncates either destination.
    plugins_json = generate_plugins_json(plugins)
    marketplace = generate_marketplace_json(
        [marketplace_entry(plugin) for plugin in plugins]
    )
    destinations = (
        (args.output_dir / "plugins.json", args.output_dir / ".agents/plugins/marketplace.json")
        if args.output_dir
        else (OUTPUT, MARKETPLACE_OUTPUT)
    )
    outputs = {
        destinations[0]: json.dumps(plugins_json, indent=2) + "\n",
        destinations[1]: json.dumps(marketplace, indent=2) + "\n",
    }
    if args.check:
        mismatches = []
        for destination, content in outputs.items():
            if not destination.is_file() or destination.read_text() != content:
                mismatches.append(str(destination))
        if mismatches:
            raise SystemExit("Generated feeds differ or are missing: " + ", ".join(mismatches))
        print("Generated feeds match; no files written.")
        return
    for destination, content in outputs.items():
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content)
        print(f"Wrote: {destination}")
    print("Done!")


if __name__ == "__main__":
    main(sys.argv[1:])
