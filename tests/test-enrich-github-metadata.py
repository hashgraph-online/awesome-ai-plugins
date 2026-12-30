from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts/enrich_github_metadata.py"
SPEC = importlib.util.spec_from_file_location("enrich_github_metadata", SCRIPT_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class FakeResponse:
    def __init__(self, payload: dict, status: int = 200) -> None:
        self.payload = payload
        self.status = status
        self.headers: dict = {}

    def __enter__(self) -> "FakeResponse":
        return self

    def __exit__(self, *args: object) -> None:
        return None

    def read(self) -> bytes:
        return json.dumps(self.payload).encode("utf-8")


def write_catalog(directory: Path, entries: list[dict]) -> None:
    (directory / "plugins.json").write_text(json.dumps(entries), encoding="utf-8")


class EnrichmentTests(unittest.TestCase):
    def test_load_catalog_repos_dedupes_and_sorts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_catalog(root, [
                {"owner": "b-co", "repo": "two"},
                {"owner": "a-co", "repo": "one"},
                {"owner": "b-co", "repo": "two"},
                {"owner": "", "repo": "skipped"},
            ])
            with patch.object(MODULE, "PLUGINS_JSON", root / "plugins.json"):
                self.assertEqual(MODULE.load_catalog_repos(root / "plugins.json"), ["a-co/one", "b-co/two"])

    def test_commercial_filter_selects_flagged_entries_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_catalog(root, [
                {"owner": "a", "repo": "oss", "commercial_candidate": False},
                {"owner": "b", "repo": "saas", "commercial_candidate": True},
                {"owner": "c", "repo": "unflagged"},
            ])
            keys = MODULE.load_commercial_repo_keys(root / "plugins.json")
            self.assertEqual(keys, {"b/saas"})

    def test_normalize_homepage_rejects_github_and_non_http(self) -> None:
        self.assertEqual(MODULE.normalize_homepage("https://product.example.com"), "https://product.example.com")
        self.assertIsNone(MODULE.normalize_homepage("https://github.com/owner/repo"))
        self.assertIsNone(MODULE.normalize_homepage("https://owner.github.io/docs"))
        self.assertIsNone(MODULE.normalize_homepage("ftp://example.com"))
        self.assertIsNone(MODULE.normalize_homepage(""))
        self.assertIsNone(MODULE.normalize_homepage(None))
        self.assertIsNone(MODULE.normalize_homepage(42))

    def test_fetch_repo_metadata_extracts_public_fields(self) -> None:
        payload = {
            "homepage": "https://product.example.com",
            "stargazers_count": 1234,
            "language": "Python",
            "pushed_at": "2026-01-01T00:00:00Z",
            "archived": False,
        }
        with patch.object(MODULE, "github_request", return_value=(200, payload, {})):
            record = MODULE.fetch_repo_metadata("o/r", token=None, sleep_seconds=0, last_enriched_at=None)
        self.assertIsNotNone(record)
        assert record is not None
        self.assertEqual(record["homepage"], "https://product.example.com")
        self.assertEqual(record["stars"], 1234)
        self.assertEqual(record["primaryLanguage"], "Python")
        self.assertFalse(record["archived"])
        self.assertFalse(record["missing"])

    def test_fetch_repo_metadata_marks_missing_on_404(self) -> None:
        with patch.object(MODULE, "github_request", return_value=(404, None, {})):
            record = MODULE.fetch_repo_metadata("o/gone", token=None, sleep_seconds=0, last_enriched_at=None)
        self.assertEqual(record, {"missing": True})

    def test_fetch_repo_metadata_tolerates_transient_failure(self) -> None:
        def raising(_url: str, _token: object) -> tuple[int, dict | None, dict]:
            raise urllib.error.URLError("connection reset")

        with patch.object(MODULE, "github_request", side_effect=raising):
            with patch.object(MODULE.time, "sleep", lambda _s: None):
                record = MODULE.fetch_repo_metadata("o/r", token=None, sleep_seconds=0, last_enriched_at=None)
        self.assertIsNone(record)

    def test_merge_cache_preserves_prior_records_on_transient_failure(self) -> None:
        existing = {
            "schemaVersion": 1,
            "repos": {
                "a/one": {"homepage": "https://a.example.com", "stars": 5, "enrichedAt": "2026-01-01T00:00:00Z"},
            },
        }
        merged = MODULE.merge_cache(
            existing,
            {"a/one": None, "b/two": {"missing": False, "homepage": None, "stars": 10}},
            "2026-02-01T00:00:00Z",
        )
        self.assertEqual(merged["repos"]["a/one"]["stars"], 5)
        self.assertEqual(merged["repos"]["a/one"]["enrichedAt"], "2026-01-01T00:00:00Z")
        self.assertEqual(merged["repos"]["b/two"]["enrichedAt"], "2026-02-01T00:00:00Z")
        self.assertEqual(merged["schemaVersion"], 1)

    def test_offline_mode_never_touches_network(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_catalog(root, [{"owner": "a", "repo": "one"}])
            output = root / "out.json"
            with patch.object(MODULE, "PLUGINS_JSON", root / "plugins.json"):
                with patch.object(MODULE, "github_request") as request_mock:
                    code = MODULE.main(["--offline", "--output", str(output)])
            self.assertEqual(code, 0)
            request_mock.assert_not_called()
            self.assertFalse(output.exists())

    def test_full_run_writes_versioned_cache(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_catalog(root, [
                {"owner": "a", "repo": "one", "commercial_candidate": True},
                {"owner": "b", "repo": "two", "commercial_candidate": True},
            ])
            output = root / "data" / "meta.json"
            payload = {
                "homepage": "https://a.example.com",
                "stargazers_count": 42,
                "language": "Go",
                "pushed_at": "2026-01-15T00:00:00Z",
                "archived": False,
            }
            with patch.object(MODULE, "PLUGINS_JSON", root / "plugins.json"):
                with patch.object(MODULE, "github_request", return_value=(200, payload, {})):
                    with patch.object(MODULE.time, "sleep", lambda _s: None):
                        code = MODULE.main(["--commercial-only", "--output", str(output)])
            self.assertEqual(code, 0)
            cache = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(cache["schemaVersion"], 1)
            self.assertEqual(sorted(cache["repos"]), ["a/one", "b/two"])
            self.assertEqual(cache["repos"]["a/one"]["stars"], 42)
            self.assertIn("generatedAt", cache)

    def test_rate_limit_exhaustion_persists_partial_progress(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_catalog(root, [
                {"owner": "a", "repo": "one"},
                {"owner": "b", "repo": "two"},
            ])
            output = root / "meta.json"
            payload = {"homepage": None, "stargazers_count": 1, "language": None, "pushed_at": None, "archived": False}

            calls = {"count": 0}

            def flaky(_url: str, _token: object) -> tuple[int, dict | None, dict]:
                calls["count"] += 1
                if calls["count"] > 1:
                    raise MODULE.EnrichmentError("GitHub rate limit exhausted")
                return (200, payload, {})

            with patch.object(MODULE, "PLUGINS_JSON", root / "plugins.json"):
                with patch.object(MODULE, "github_request", side_effect=flaky):
                    with patch.object(MODULE.time, "sleep", lambda _s: None):
                        code = MODULE.main(["--output", str(output)])
            self.assertEqual(code, 2)
            cache = json.loads(output.read_text(encoding="utf-8"))
            self.assertIn("a/one", cache["repos"])


if __name__ == "__main__":
    unittest.main()
