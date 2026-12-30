"""Export a prioritized commercial-vendor outreach list from public metadata.

Usage:
    python3 scripts/export_vendor_outreach.py --output /tmp/vendor-outreach.csv
    python3 scripts/export_vendor_outreach.py --format json --min-stars 5

Reads plugins.json plus the enrichment cache at data/github-repo-metadata.json
(both public data) and writes a ranked prospect list for the commercial-vendor
outreach program. The ranking is deterministic and documented so the export is
reproducible: reachable company homepage first, then star count as a proxy for
the size of the user base a vendor has to protect.

The export contains only public catalog and GitHub metadata. It never includes
emails, traffic data, or anything scraped beyond the catalog itself — contact
details are deliberately left to the operator reviewing each vendor's own site.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGINS_JSON = REPO_ROOT / "plugins.json"
METADATA_JSON = REPO_ROOT / "data" / "github-repo-metadata.json"

# Package registries and reference sites are external, but they are not a
# company homepage: ranking treats them as unreachable while the row keeps the
# link for the operator.
REFERENCE_HOSTS = (
    "npmjs.com",
    "pypi.org",
    "crates.io",
    "docs.rs",
    "arxiv.org",
    "wikipedia.org",
    "ietf.org",
    "w3.org",
)

EXPORT_FIELDS = [
    "rank",
    "repo_key",
    "name",
    "homepage",
    "stars",
    "category",
    "platform",
    "description",
    "github_url",
    "archived",
    "pushed_at",
]


def load_plugins(path: Path) -> dict[str, dict]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    plugins = payload if isinstance(payload, list) else payload.get("plugins", [])
    keyed: dict[str, dict] = {}
    for entry in plugins:
        if not isinstance(entry, dict):
            continue
        owner = str(entry.get("owner", "")).strip()
        repo = str(entry.get("repo", "")).strip()
        if owner and repo:
            keyed[f"{owner}/{repo}"] = entry
    return keyed


def load_metadata(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    payload = json.loads(path.read_text(encoding="utf-8"))
    repos = payload.get("repos", {})
    return repos if isinstance(repos, dict) else {}


def is_company_homepage(url: object) -> bool:
    if not isinstance(url, str) or not url:
        return False
    import urllib.parse

    host = (urllib.parse.urlsplit(url).hostname or "").strip(".").lower()
    return bool(host) and not any(
        host == ref or host.endswith(f".{ref}") for ref in REFERENCE_HOSTS
    )


def score_candidate(plugin: dict, metadata: dict) -> tuple[int, int, int]:
    """Rank tuple: (has_homepage, stars, recency-bucket) — sorted descending.

    Recency is a coarse bucket so a project with a push in the last year
    outranks a dormant one at equal popularity; exact timestamps stay in the
    export for the operator.
    """
    has_homepage = 1 if is_company_homepage(metadata.get("homepage")) else 0
    stars = metadata.get("stars") if isinstance(metadata.get("stars"), int) else 0
    pushed_at = str(metadata.get("pushedAt") or "")
    recency = 1 if pushed_at[:4] >= "2025" else 0
    return (has_homepage, stars, recency)


def build_outreach_rows(
    plugins: dict[str, dict],
    metadata: dict[str, dict],
    min_stars: int,
) -> list[dict]:
    rows = []
    for key, plugin in plugins.items():
        if plugin.get("commercial_candidate") is not True:
            continue
        meta = metadata.get(key) or {}
        if meta.get("missing") or meta.get("archived"):
            continue
        stars = meta.get("stars") if isinstance(meta.get("stars"), int) else 0
        if stars < min_stars:
            continue
        rows.append(
            {
                "repo_key": key,
                "name": str(plugin.get("name", "")).strip(),
                "homepage": meta.get("homepage") or "",
                "stars": stars,
                "category": str(plugin.get("category", "")).strip(),
                "platform": str(plugin.get("platform", "")).strip(),
                "description": str(plugin.get("description", "")).strip(),
                "github_url": str(plugin.get("url", "")).strip(),
                "archived": bool(meta.get("archived")),
                "pushed_at": str(meta.get("pushedAt") or ""),
                "_score": score_candidate(plugin, meta),
            }
        )
    rows.sort(key=lambda row: row["_score"], reverse=True)
    for rank, row in enumerate(rows, start=1):
        row["rank"] = rank
        del row["_score"]
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None, help="Destination file (stdout when omitted).")
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    parser.add_argument("--min-stars", type=int, default=0, help="Minimum GitHub stars to include.")
    parser.add_argument("--plugins", type=Path, default=PLUGINS_JSON)
    parser.add_argument("--metadata", type=Path, default=METADATA_JSON)
    args = parser.parse_args(argv)

    plugins = load_plugins(args.plugins)
    metadata = load_metadata(args.metadata)
    rows = build_outreach_rows(plugins, metadata, args.min_stars)

    if not rows:
        print("no commercial candidates matched the filters", file=sys.stderr)
        return 1

    if args.format == "json":
        text = json.dumps(rows, indent=1) + "\n"
    else:
        import io

        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in EXPORT_FIELDS})
        text = buffer.getvalue()

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
        print(f"wrote {len(rows)} rows to {args.output}", file=sys.stderr)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
