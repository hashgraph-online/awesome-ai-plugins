from __future__ import annotations

import csv
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts/export_vendor_outreach.py"
SPEC = importlib.util.spec_from_file_location("export_vendor_outreach", SCRIPT_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def fixture_plugins() -> dict[str, dict]:
    return {
        "big-co/product": {
            "owner": "big-co",
            "repo": "product",
            "name": "BigCo",
            "url": "https://github.com/big-co/product",
            "description": "Hosted MCP platform",
            "category": "Platforms",
            "platform": "mcp",
            "commercial_candidate": True,
        },
        "small-co/tool": {
            "owner": "small-co",
            "repo": "tool",
            "name": "SmallCo",
            "url": "https://github.com/small-co/tool",
            "description": "SaaS helper",
            "category": "Tools",
            "platform": "codex",
            "commercial_candidate": True,
        },
        "oss/devtools": {
            "owner": "oss",
            "repo": "devtools",
            "name": "Oss",
            "url": "https://github.com/oss/devtools",
            "description": "Free forever",
            "category": "Tools",
            "platform": "codex",
            "commercial_candidate": False,
        },
        "dead-co/gone": {
            "owner": "dead-co",
            "repo": "gone",
            "name": "DeadCo",
            "url": "https://github.com/dead-co/gone",
            "description": "enterprise suite",
            "category": "Platforms",
            "platform": "mcp",
            "commercial_candidate": True,
        },
    }


def fixture_metadata() -> dict[str, dict]:
    return {
        "big-co/product": {
            "missing": False,
            "homepage": "https://bigco.example.com",
            "stars": 900,
            "pushedAt": "2026-01-10T00:00:00Z",
            "archived": False,
        },
        "small-co/tool": {
            "missing": False,
            "homepage": None,
            "stars": 40,
            "pushedAt": "2026-01-05T00:00:00Z",
            "archived": False,
        },
        "dead-co/gone": {"missing": True},
    }


class OutreachExportTests(unittest.TestCase):
    def test_ranks_homepage_then_stars_and_excludes_non_commercial(self) -> None:
        rows = MODULE.build_outreach_rows(fixture_plugins(), fixture_metadata(), min_stars=0)
        keys = [row["repo_key"] for row in rows]
        self.assertEqual(keys, ["big-co/product", "small-co/tool"])
        self.assertNotIn("oss/devtools", keys)
        self.assertNotIn("dead-co/gone", keys)
        self.assertEqual(rows[0]["rank"], 1)
        self.assertEqual(rows[0]["homepage"], "https://bigco.example.com")
        self.assertEqual(rows[0]["stars"], 900)

    def test_min_stars_filters_tail(self) -> None:
        rows = MODULE.build_outreach_rows(fixture_plugins(), fixture_metadata(), min_stars=100)
        self.assertEqual([row["repo_key"] for row in rows], ["big-co/product"])

    def test_archived_repos_are_excluded(self) -> None:
        metadata = fixture_metadata()
        metadata["big-co/product"] = {**metadata["big-co/product"], "archived": True}
        rows = MODULE.build_outreach_rows(fixture_plugins(), metadata, min_stars=0)
        self.assertNotIn("big-co/product", [row["repo_key"] for row in rows])

    def test_csv_export_shape(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plugins_path = root / "plugins.json"
            metadata_path = root / "meta.json"
            output = root / "out.csv"
            plugins_path.write_text(json.dumps(list(fixture_plugins().values())), encoding="utf-8")
            metadata_path.write_text(
                json.dumps({"schemaVersion": 1, "repos": fixture_metadata()}), encoding="utf-8"
            )
            code = MODULE.main([
                "--plugins", str(plugins_path),
                "--metadata", str(metadata_path),
                "--output", str(output),
            ])
            self.assertEqual(code, 0)
            rows = list(csv.DictReader(io.StringIO(output.read_text(encoding="utf-8"))))
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]["repo_key"], "big-co/product")
            self.assertIn("rank", rows[0])
            # No emails or private fields ever appear in the export.
            self.assertNotIn("email", rows[0])

    def test_json_export_shape(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plugins_path = root / "plugins.json"
            metadata_path = root / "meta.json"
            output = root / "out.json"
            plugins_path.write_text(json.dumps(list(fixture_plugins().values())), encoding="utf-8")
            metadata_path.write_text(
                json.dumps({"schemaVersion": 1, "repos": fixture_metadata()}), encoding="utf-8"
            )
            code = MODULE.main([
                "--plugins", str(plugins_path),
                "--metadata", str(metadata_path),
                "--output", str(output),
                "--format", "json",
                "--min-stars", "100",
            ])
            self.assertEqual(code, 0)
            rows = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["repo_key"], "big-co/product")

    def test_empty_result_is_a_clean_failure(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plugins_path = root / "plugins.json"
            metadata_path = root / "meta.json"
            output = root / "out.csv"
            plugins_path.write_text(json.dumps([]), encoding="utf-8")
            metadata_path.write_text(json.dumps({"repos": {}}), encoding="utf-8")
            code = MODULE.main([
                "--plugins", str(plugins_path),
                "--metadata", str(metadata_path),
                "--output", str(output),
            ])
            self.assertEqual(code, 1)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
