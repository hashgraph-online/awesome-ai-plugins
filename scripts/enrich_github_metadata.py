"""Enrich catalog repositories with public GitHub metadata.

Usage:
    python3 scripts/enrich_github_metadata.py
    python3 scripts/enrich_github_metadata.py --commercial-only --output data/github-repo-metadata.json
    python3 scripts/enrich_github_metadata.py --offline  # validation only, no network

For every unique owner/repo in plugins.json this script reads the public
GitHub repository metadata (homepage, star count, primary language, last push,
archived flag) and writes a versioned cache at data/github-repo-metadata.json.
The generator merge and the commercial-outreach export consume that cache, so
the network pass only needs to run when the data is intentionally refreshed.

The cache is public knowledge only: fields come verbatim from the unauthenticated
shape of the GitHub repositories API. It never stores tokens, emails, or traffic
data. Set GITHUB_TOKEN to raise the rate limit from 60 to 5000 requests/hour.
"""

from __future__ import annotations

import argparse
import datetime
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGINS_JSON = REPO_ROOT / "plugins.json"
DEFAULT_OUTPUT = REPO_ROOT / "data" / "github-repo-metadata.json"
SCHEMA_VERSION = 1
API_BASE = "https://api.github.com"
REQUEST_TIMEOUT_SECONDS = 20
# Unauthenticated traffic shares 60 requests/hour; leaving headroom for the
# operator's other uses matters more than finishing a few seconds sooner.
UNAUTHENTICATED_DELAY_SECONDS = 65.0 / 60.0
AUTHENTICATED_DELAY_SECONDS = 0.1
MAX_RETRIES_PER_REPO = 2

CACHE_KEY_REPOS = "repos"


class EnrichmentError(RuntimeError):
    """Fatal operator-facing failure (bad input, exhausted rate limit)."""


def load_catalog_repos(plugins_path: Path) -> list[str]:
    """Return sorted unique owner/repo keys for every catalog entry."""
    try:
        payload = json.loads(plugins_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise EnrichmentError(f"catalog feed not found: {plugins_path}") from exc
    except json.JSONDecodeError as exc:
        raise EnrichmentError(f"catalog feed is not valid JSON: {exc}") from exc

    plugins = payload if isinstance(payload, list) else payload.get("plugins", [])
    keys = set()
    for entry in plugins:
        if not isinstance(entry, dict):
            continue
        owner = str(entry.get("owner", "")).strip()
        repo = str(entry.get("repo", "")).strip()
        if owner and repo:
            keys.add(f"{owner}/{repo}")
    return sorted(keys)


def load_commercial_repo_keys(plugins_path: Path) -> set[str]:
    """Return the subset of catalog keys flagged as commercial candidates."""
    payload = json.loads(plugins_path.read_text(encoding="utf-8"))
    plugins = payload if isinstance(payload, list) else payload.get("plugins", [])
    keys = set()
    for entry in plugins:
        if isinstance(entry, dict) and entry.get("commercial_candidate") is True:
            owner = str(entry.get("owner", "")).strip()
            repo = str(entry.get("repo", "")).strip()
            if owner and repo:
                keys.add(f"{owner}/{repo}")
    return keys


def normalize_homepage(raw: object) -> str | None:
    """Keep only non-GitHub http(s) homepages, mirroring the generator rule."""
    if not isinstance(raw, str):
        return None
    candidate = raw.strip().rstrip(".,;:!?")
    if not candidate:
        return None
    parsed = urllib.parse.urlsplit(candidate)
    if parsed.scheme.lower() not in {"http", "https"}:
        return None
    host = (parsed.hostname or "").strip(".").lower()
    if not host or host in {"localhost", "github.com"}:
        return None
    if host.endswith(".github.com") or host.endswith(".github.io"):
        return None
    return candidate


def github_request(url: str, token: str | None) -> tuple[int, dict | None, dict]:
    """One API call returning (status, json_payload, headers)."""
    request = urllib.request.Request(url)
    request.add_header("Accept", "application/vnd.github+json")
    request.add_header("User-Agent", "awesome-ai-plugins-metadata-enrichment")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            body = response.read().decode("utf-8")
            return response.status, json.loads(body), dict(response.headers)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return 404, None, dict(exc.headers or {})
        if exc.code in {403, 429}:
            remaining = (exc.headers or {}).get("X-RateLimit-Remaining", "")
            if remaining == "0":
                reset = (exc.headers or {}).get("X-RateLimit-Reset", "")
                raise EnrichmentError(
                    "GitHub rate limit exhausted"
                    + (f"; resets at epoch {reset}" if reset else "")
                ) from exc
        raise


def fetch_repo_metadata(
    key: str,
    token: str | None,
    sleep_seconds: float,
    last_enriched_at: str | None,
) -> dict | None:
    """Fetch one repository's public metadata, or None when unchanged/missing.

    `last_enriched_at` is reserved for a future conditional-request pass; the
    caller decides freshness policy by comparing enrichedAt values.
    """
    del last_enriched_at  # freshness policy lives with the caller for now
    owner, _, repo = key.partition("/")
    url = f"{API_BASE}/repos/{urllib.parse.quote(owner)}/{urllib.parse.quote(repo)}"
    payload: dict | None = None
    for attempt in range(MAX_RETRIES_PER_REPO + 1):
        try:
            status, body, _headers = github_request(url, token)
        except urllib.error.URLError:
            if attempt >= MAX_RETRIES_PER_REPO:
                return None
            time.sleep(max(sleep_seconds, 2.0))
            continue
        if status == 404:
            return {"missing": True}
        if status == 200 and isinstance(body, dict):
            payload = body
            break
        return None
    if payload is None:
        return None
    return {
        "missing": False,
        "homepage": normalize_homepage(payload.get("homepage")),
        "stars": payload.get("stargazers_count")
        if isinstance(payload.get("stargazers_count"), int)
        else None,
        "primaryLanguage": payload.get("language")
        if isinstance(payload.get("language"), str)
        else None,
        "pushedAt": payload.get("pushed_at")
        if isinstance(payload.get("pushed_at"), str)
        else None,
        "archived": payload.get("archived") is True,
    }


def merge_cache(
    existing: dict,
    updates: dict[str, dict | None],
    now_iso: str,
) -> dict:
    """Merge fresh fetch results into the prior cache without losing repos.

    A transient network failure (`None`) keeps the previous record; a 404 is
    recorded as missing so repeat passes stop re-fetching dead entries.
    """
    repos = dict(existing.get(CACHE_KEY_REPOS, {}))
    for key, record in updates.items():
        if record is None:
            continue
        repos[key] = {**record, "enrichedAt": now_iso}
    return {
        "schemaVersion": SCHEMA_VERSION,
        "generatedAt": now_iso,
        CACHE_KEY_REPOS: dict(sorted(repos.items())),
    }


def load_existing_cache(path: Path) -> dict:
    if not path.exists():
        return {"schemaVersion": SCHEMA_VERSION, CACHE_KEY_REPOS: {}}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {"schemaVersion": SCHEMA_VERSION, CACHE_KEY_REPOS: {}}
    if not isinstance(payload, dict) or not isinstance(payload.get(CACHE_KEY_REPOS), dict):
        return {"schemaVersion": SCHEMA_VERSION, CACHE_KEY_REPOS: {}}
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Cache destination (default: data/github-repo-metadata.json).",
    )
    parser.add_argument(
        "--commercial-only",
        action="store_true",
        help="Restrict fetching to commercial_candidate entries.",
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Validate inputs and merge logic without any network access.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Fetch at most N repos (operator smoke runs).",
    )
    args = parser.parse_args(argv)

    keys = load_catalog_repos(PLUGINS_JSON)
    if args.commercial_only:
        commercial = load_commercial_repo_keys(PLUGINS_JSON)
        keys = [key for key in keys if key in commercial]
    if args.limit > 0:
        keys = keys[: args.limit]

    existing = load_existing_cache(args.output)
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    if args.offline:
        print(
            f"offline validation ok: {len(keys)} repos in scope, "
            f"{len(existing.get(CACHE_KEY_REPOS, {}))} already cached"
        )
        return 0

    import os

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or None
    delay = AUTHENTICATED_DELAY_SECONDS if token else UNAUTHENTICATED_DELAY_SECONDS
    if not token and len(keys) > 50:
        print(
            "warning: no GITHUB_TOKEN set; unauthenticated rate limit is 60/hour "
            f"and {len(keys)} repos will take hours. Set GITHUB_TOKEN or use --limit.",
            file=sys.stderr,
        )

    updates: dict[str, dict | None] = {}
    failures = 0
    try:
        for index, key in enumerate(keys):
            if index:
                time.sleep(delay)
            prior = existing.get(CACHE_KEY_REPOS, {}).get(key, {})
            updates[key] = fetch_repo_metadata(
                key,
                token,
                sleep_seconds=0,
                last_enriched_at=prior.get("enrichedAt") if isinstance(prior, dict) else None,
            )
            if updates[key] is None:
                failures += 1
            if (index + 1) % 25 == 0:
                print(f"progress: {index + 1}/{len(keys)} repositories")
    except EnrichmentError as exc:
        print(f"error: {exc}", file=sys.stderr)
        # Persist whatever completed so the next run resumes cheaply.
        merged = merge_cache(existing, updates, now_iso)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(merged, indent=1, sort_keys=False) + "\n", encoding="utf-8")
        return 2

    merged = merge_cache(existing, updates, now_iso)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(merged, indent=1, sort_keys=False) + "\n", encoding="utf-8")
    fresh = sum(1 for record in updates.values() if record and not record.get("missing"))
    missing = sum(1 for record in updates.values() if record and record.get("missing"))
    print(
        f"wrote {args.output}: {fresh} enriched, {missing} missing, "
        f"{failures} transient failures, {len(merged[CACHE_KEY_REPOS])} total cached"
    )
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
