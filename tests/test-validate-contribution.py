from __future__ import annotations

import difflib
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts/validate-contribution.py"
SPEC = importlib.util.spec_from_file_location("validate_contribution", SCRIPT_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

Contribution = MODULE.Contribution


def contribution(repo: str = "example-plugin") -> Contribution:
    return Contribution(
        display_name="Example Plugin",
        url=f"https://github.com/example/{repo}",
        owner="example",
        repo=repo,
        description="An example plugin.",
    )


def marked_contribution(marker: str) -> Contribution:
    return Contribution(
        display_name="Example Plugin",
        url="https://github.com/example/example-plugin",
        owner="example",
        repo="example-plugin",
        description=f"An example plugin. <!-- platform: {marker} -->",
    )


MAINTAINED_WORKFLOW = """
name: Scan
on:
  push:
  pull_request:
jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: hashgraph-online/ai-plugin-scanner-action@abc123
"""

UNRELATED_WORKFLOW = """
name: CI
on:
  push:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - run: echo ok
"""


class ValidateContributionTests(unittest.TestCase):
    def test_manual_pull_request_number_skips_closed_pull_requests(self) -> None:
        def payload(state: str) -> dict[str, object]:
            return {
                "number": 7,
                "state": state,
                "title": "Add example plugin",
                "user": {"login": "octocat"},
                "head": {"ref": "add-plugin", "sha": "a" * 40, "repo": {"full_name": "octocat/awesome-ai-plugins"}},
                "base": {"ref": "main", "sha": "b" * 40},
            }

        for state, expected in (("open", [7]), ("closed", [])):
            with patch.object(MODULE, "github_json", return_value=payload(state)):
                pull_requests = MODULE.list_open_pull_requests("hashgraph-online/awesome-ai-plugins", 7)
            self.assertEqual([pull.number for pull in pull_requests], expected)

    def test_open_pull_request_compares_exact_commit_from_renamed_fork(self) -> None:
        catalog = "hashgraph-online/awesome-ai-plugins"
        pull = MODULE.OpenPullRequest(
            number=7,
            title="Add example plugin",
            head_repository="octocat/renamed-catalog-fork",
            head_ref="add-plugin",
            head_sha="a" * 40,
            base_ref="main",
            base_sha="b" * 40,
        )
        base_readme = "## Community Plugins\n\n### Tools & Integrations\n\n"
        head_readme = base_readme + "- [Example Plugin](https://github.com/example/example-plugin) - An example plugin.\n"
        with (
            patch.object(MODULE, "github_json", return_value={"merge_base_commit": {"sha": "c" * 40}}) as compare,
            patch.object(MODULE, "content_file", side_effect=[base_readme, head_readme]) as read_content,
        ):
            entries = MODULE.entries_for_open_pull_request(catalog, pull)
        compare.assert_called_once_with(f"https://api.github.com/repos/{catalog}/compare/main...{pull.head_sha}")
        self.assertEqual(read_content.call_args_list[-1].args, (pull.head_repository, "README.md", pull.head_sha))
        self.assertEqual([entry.repo for entry in entries], ["example-plugin"])

    def test_repository_without_scanner_ci_is_valid_and_enters_scan_matrix(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            matrix_path = Path(directory) / "matrix.json"
            with patch.object(MODULE, "workflow_files", return_value=[]):
                inspection = MODULE.inspect_scanner_ci(contribution())
                self.assertEqual(inspection.status, "not_detected")
                MODULE.write_matrix(matrix_path, [contribution()])
            payload = json.loads(matrix_path.read_text(encoding="utf-8"))
            self.assertEqual(
                payload,
                [{"owner": "example", "repo": "example-plugin"}],
            )

    def test_repository_with_scanner_ci_is_marked_maintained(self) -> None:
        with patch.object(
            MODULE,
            "workflow_files",
            return_value=[("scan.yml", MAINTAINED_WORKFLOW)],
        ):
            inspection = MODULE.inspect_scanner_ci(contribution())
        self.assertEqual(inspection.status, "maintained")
        self.assertEqual(inspection.workflow_paths, ("scan.yml",))

    def test_ecosystem_validation_accepts_codex_manifest(self) -> None:
        tree = {"tree": [{"path": ".codex-plugin/plugin.json"}]}
        with patch.object(MODULE, "github_json", return_value=tree), patch.object(
            MODULE, "content_file", return_value=""
        ):
            evidence = MODULE.validate_ecosystem_entry(contribution(), "main")
        self.assertEqual(evidence.surfaces, ("codex",))

    def test_ecosystem_validation_accepts_herdr_manifest(self) -> None:
        tree = {"tree": [{"path": "herdr-plugin.toml"}]}
        with patch.object(MODULE, "github_json", return_value=tree), patch.object(
            MODULE, "content_file", return_value=""
        ):
            evidence = MODULE.validate_ecosystem_entry(contribution(), "main")
        self.assertEqual(evidence.surfaces, ("herdr",))

    def test_ecosystem_validation_accepts_documented_omp_plugin_install(self) -> None:
        tree = {"tree": [{"path": "README.md"}]}
        for readme in (
            "```sh\n"
            "omp plugin marketplace add https://github.com/example/example-plugin/releases/latest/download/marketplace.json\n"
            "omp plugin install example-plugin@example-plugin\n"
            "```",
            "Run `omp plugin install example-plugin@community` to install.",
        ):
            with self.subTest(readme=readme), patch.object(
                MODULE, "github_json", return_value=tree
            ), patch.object(MODULE, "content_file", return_value=readme):
                evidence = MODULE.validate_ecosystem_entry(contribution(), "main")
                self.assertEqual(evidence.surfaces, ("documented-install",))

    def test_ecosystem_validation_rejects_non_install_omp_examples(self) -> None:
        tree = {"tree": [{"path": "README.md"}]}
        for readme in (
            "An OMP plugin for developers.",
            "omp plugin marketplace add https://github.com/example/example-plugin/releases/latest/download/marketplace.json",
            "omp plugin remove example-plugin@community",
            "omp plugin install example-plugin",
            "omp plugin install example-plugin@",
            "omp plugin install @community",
            "omp plugin install example-plugin@community@extra",
            "other-omp plugin install example-plugin@community",
            "echo omp plugin install example-plugin@community",
            "omp plugin install\nexample-plugin@community",
        ):
            with self.subTest(readme=readme), patch.object(
                MODULE, "github_json", return_value=tree
            ), patch.object(MODULE, "content_file", return_value=readme):
                with self.assertRaisesRegex(MODULE.ValidationError, "recognized AI extension surface"):
                    MODULE.validate_ecosystem_entry(contribution(), "main")

    def test_ecosystem_validation_accepts_documented_pi_roam_plugin_install(self) -> None:
        tree = {"tree": [{"path": "README.md"}]}
        for readme in (
            "```sh\npi-roam plugin install git:github.com/example/example-plugin\n```",
            "Run `pi-roam plugin install npm:example-plugin` to install.",
            "$ pi-roam plugin install git:github.com/example/example-plugin@v1.2",
            "pi-roam plugin install git:github.com/example/example-plugin --yes",
        ):
            with self.subTest(readme=readme), patch.object(
                MODULE, "github_json", return_value=tree
            ), patch.object(MODULE, "content_file", return_value=readme):
                evidence = MODULE.validate_ecosystem_entry(contribution(), "main")
                self.assertEqual(evidence.surfaces, ("documented-install",))

    def test_ecosystem_validation_rejects_non_install_pi_roam_examples(self) -> None:
        tree = {"tree": [{"path": "README.md"}]}
        for readme in (
            "A Pi Roam plugin for developers.",
            "pi-roam plugin remove git:github.com/example/example-plugin",
            "pi-roam plugin install",
            "pi-roam plugin install git:example-plugin",
            "pi-roam plugin install git:github.com/example",
            "other-pi-roam plugin install git:github.com/example/example-plugin",
            "echo pi-roam plugin install git:github.com/example/example-plugin",
            "pi-roam plugin install\ngit:github.com/example/example-plugin",
        ):
            with self.subTest(readme=readme), patch.object(
                MODULE, "github_json", return_value=tree
            ), patch.object(MODULE, "content_file", return_value=readme):
                with self.assertRaisesRegex(MODULE.ValidationError, "recognized AI extension surface"):
                    MODULE.validate_ecosystem_entry(contribution(), "main")

    def test_large_recursive_tree_keeps_nested_skill_discovery(self) -> None:
        tree = (
            b'{"tree":[{"path":"plugins/example/skills/review/SKILL.md"}],"extra":"'
            + b"x" * MODULE.MAX_GITHUB_JSON_BYTES
            + b'"}'
        )

        def request(url, *, max_bytes):
            self.assertIn("/git/trees/main?recursive=1", url)
            if len(tree) > max_bytes:
                raise MODULE.ValidationError("response exceeded configured limit")
            return tree

        with patch.object(MODULE, "request_bytes", side_effect=request), patch.object(
            MODULE, "content_file", return_value=""
        ):
            evidence = MODULE.validate_ecosystem_entry(contribution(), "main")
        self.assertEqual(evidence.surfaces, ("agent-skills",))

    def test_ecosystem_validation_accepts_nested_agent_skill(self) -> None:
        tree = {"tree": [{"path": "vendor/skills/review/SKILL.md"}]}
        with patch.object(MODULE, "github_json", return_value=tree), patch.object(
            MODULE, "content_file", return_value=""
        ):
            evidence = MODULE.validate_ecosystem_entry(contribution(), "main")
        self.assertEqual(evidence.surfaces, ("agent-skills",))

    def test_ecosystem_validation_records_guard_signals_from_readme(self) -> None:
        tree = {"tree": [{"path": ".mcp.json"}]}
        with patch.object(MODULE, "github_json", return_value=tree), patch.object(
            MODULE, "content_file", return_value="Writes use reconciliation and produce signed receipts."
        ):
            evidence = MODULE.validate_ecosystem_entry(contribution(), "main")
        self.assertEqual(evidence.guard_signals, ("receipts", "reconciliation"))

    def test_ecosystem_validation_rejects_repository_without_extension_surface(self) -> None:
        with patch.object(MODULE, "github_json", return_value={"tree": []}), patch.object(
            MODULE, "content_file", return_value="A Python library."
        ):
            with self.assertRaisesRegex(MODULE.ValidationError, "recognized AI extension surface"):
                MODULE.validate_ecosystem_entry(contribution(), "main")

    def test_ecosystem_validation_rejects_standalone_marker_for_agent_skills(self) -> None:
        tree = {"tree": [{"path": "skills/example/SKILL.md"}]}
        with patch.object(MODULE, "github_json", return_value=tree), patch.object(
            MODULE, "content_file", return_value="npx skills add example/example-plugin"
        ):
            with self.assertRaisesRegex(MODULE.ValidationError, "Agent Skills extension"):
                MODULE.validate_ecosystem_entry(marked_contribution("standalone"), "main")

    def test_unreadable_workflows_are_unknown(self) -> None:
        with patch.object(
            MODULE,
            "workflow_files",
            return_value=[("scan.yml", ":\n- :")],
        ), patch.object(
            MODULE,
            "parse_workflow_document",
            side_effect=MODULE.ValidationError("invalid yaml"),
        ):
            inspection = MODULE.inspect_scanner_ci(contribution())
        self.assertEqual(inspection.status, "unknown")

    def test_missing_source_repository_fails_catalog_validation(self) -> None:
        with patch.object(
            MODULE,
            "github_json",
            side_effect=MODULE.ValidationError("source repository or workflow directory was not found"),
        ):
            with self.assertRaisesRegex(MODULE.ValidationError, "reachable public GitHub repository"):
                MODULE.ensure_public_github_repository(contribution("missing-plugin"))

    def test_source_default_branch_is_returned_only_when_conservative(self) -> None:
        for branch, expected in (("main", "main"), ("release/v2", "release/v2"),
                                 ("../main", None), ("-x", None), ("main?x=1", None), (None, None)):
            with self.subTest(branch=branch), patch.object(
                MODULE, "github_json", return_value={"default_branch": branch}
            ):
                self.assertEqual(MODULE.ensure_public_github_repository(contribution()), expected)

    def test_malformed_readme_change_still_fails(self) -> None:
        head = (
            "## Community Plugins\n"
            "- [Broken Plugin](https://example.com/not-github) - not a github repo\n"
        )
        diff = (
            "@@ -1,1 +1,2 @@\n"
            " ## Community Plugins\n"
            "+- [Broken Plugin](https://example.com/not-github) - not a github repo\n"
        )
        malformed = MODULE.malformed_community_plugin_lines(diff, "", head)
        self.assertEqual(len(malformed), 1)

    def test_reordered_existing_local_entry_is_not_malformed(self) -> None:
        local_entry = "- [Local Plugin](./plugins/local) - bundled plugin"
        base = (
            "## Community Plugins\n"
            f"{local_entry}\n"
            "- [Alpha](https://github.com/example/alpha) - first\n"
        )
        head = (
            "## Community Plugins\n"
            "- [Alpha](https://github.com/example/alpha) - first\n"
            f"{local_entry}\n"
        )
        diff = (
            "@@ -1,3 +1,3 @@\n"
            " ## Community Plugins\n"
            f"-{local_entry}\n"
            " - [Alpha](https://github.com/example/alpha) - first\n"
            f"+{local_entry}\n"
        )

        malformed = MODULE.malformed_community_plugin_lines(diff, base, head)

        self.assertEqual(malformed, [])

    def test_modified_local_entry_is_still_malformed(self) -> None:
        base_entry = "- [Local Plugin](./plugins/local) - bundled plugin"
        changed_entry = "- [Local Plugin](./plugins/renamed) - bundled plugin"
        base = f"## Community Plugins\n{base_entry}\n"
        head = f"## Community Plugins\n{changed_entry}\n"
        diff = (
            "@@ -1,2 +1,2 @@\n"
            " ## Community Plugins\n"
            f"-{base_entry}\n"
            f"+{changed_entry}\n"
        )

        malformed = MODULE.malformed_community_plugin_lines(diff, base, head)

        self.assertEqual(malformed, [changed_entry])

    def test_duplicate_existing_local_entry_is_still_malformed(self) -> None:
        local_entry = "- [Local Plugin](./plugins/local) - bundled plugin"
        base = f"## Community Plugins\n{local_entry}\n"
        head = f"## Community Plugins\n{local_entry}\n{local_entry}\n"
        diff = (
            "@@ -1,2 +1,3 @@\n"
            " ## Community Plugins\n"
            f" {local_entry}\n"
            f"+{local_entry}\n"
        )

        malformed = MODULE.malformed_community_plugin_lines(diff, base, head)

        self.assertEqual(malformed, [local_entry])

    def test_new_local_entry_is_malformed(self) -> None:
        local_entry = "- [Local Plugin](./plugins/local) - bundled plugin"
        base = "## Community Plugins\n"
        head = f"## Community Plugins\n{local_entry}\n"
        diff = (
            "@@ -1,1 +1,2 @@\n"
            " ## Community Plugins\n"
            f"+{local_entry}\n"
        )

        malformed = MODULE.malformed_community_plugin_lines(diff, base, head)

        self.assertEqual(malformed, [local_entry])

    def test_local_entry_moved_from_another_section_is_malformed(self) -> None:
        local_entry = "- [Local Plugin](./plugins/local) - bundled plugin"
        base = f"## Contents\n{local_entry}\n## Community Plugins\n"
        head = f"## Contents\n## Community Plugins\n{local_entry}\n"
        diff = (
            "@@ -1,3 +1,3 @@\n"
            " ## Contents\n"
            f"-{local_entry}\n"
            " ## Community Plugins\n"
            f"+{local_entry}\n"
        )

        malformed = MODULE.malformed_community_plugin_lines(diff, base, head)

        self.assertEqual(malformed, [local_entry])

    def test_relocated_entry_is_detected_when_base_url_only_exists_in_contents(self) -> None:
        base = (
            "## Contents\n"
            "- [Moved Plugin](https://github.com/example/moved-plugin) - moved later\n"
            "## Community Plugins\n"
            "- [Existing Plugin](https://github.com/example/existing-plugin) - already cataloged\n"
        )
        head = (
            "## Contents\n"
            "## Community Plugins\n"
            "- [Moved Plugin](https://github.com/example/moved-plugin) - moved later\n"
            "- [Existing Plugin](https://github.com/example/existing-plugin) - already cataloged\n"
        )
        diff = (
            "@@ -1,4 +1,4 @@\n"
            " ## Contents\n"
            "- [Moved Plugin](https://github.com/example/moved-plugin) - moved later\n"
            " ## Community Plugins\n"
            "+- [Moved Plugin](https://github.com/example/moved-plugin) - moved later\n"
            " - [Existing Plugin](https://github.com/example/existing-plugin) - already cataloged\n"
        )

        entries = MODULE.get_new_readme_entries_from_diff(diff, base, head)

        self.assertEqual([entry.repo for entry in entries], ["moved-plugin"])


    def test_modified_existing_listing_requires_fresh_centralized_scan(self) -> None:
        base = (
            "## Community Plugins\n"
            "- [Example Plugin](https://github.com/example/plugin) - Version 2.0.1.\n"
        )
        head = base.replace("Version 2.0.1.", "Version 2.1.0.")
        diff = "".join(
            difflib.unified_diff(
                base.splitlines(keepends=True),
                head.splitlines(keepends=True),
                fromfile="README.md",
                tofile="README.md",
                n=0,
            )
        )

        entries = MODULE.get_new_readme_entries_from_diff(diff, base, head)

        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0].repo, "plugin")
        self.assertIn("2.1.0", entries[0].description)

    def test_existing_listing_renamed_requires_fresh_centralized_scan(self) -> None:
        base = (
            "## Community Plugins\n"
            "- [Old Plugin Name](https://github.com/example/plugin) - Same source.\n"
        )
        head = base.replace("[Old Plugin Name]", "[New Plugin Name]")
        diff = "".join(
            difflib.unified_diff(
                base.splitlines(keepends=True),
                head.splitlines(keepends=True),
                fromfile="README.md",
                tofile="README.md",
                n=0,
            )
        )

        entries = MODULE.get_new_readme_entries_from_diff(diff, base, head)

        self.assertEqual([entry.display_name for entry in entries], ["New Plugin Name"])

    def test_identical_listing_reorder_does_not_rescan(self) -> None:
        base = (
            "## Community Plugins\n"
            "- [Alpha](https://github.com/example/alpha) - Alpha plugin.\n"
            "- [Beta](https://github.com/example/beta) - Beta plugin.\n"
        )
        head = (
            "## Community Plugins\n"
            "- [Beta](https://github.com/example/beta) - Beta plugin.\n"
            "- [Alpha](https://github.com/example/alpha) - Alpha plugin.\n"
        )
        diff = "".join(
            difflib.unified_diff(
                base.splitlines(keepends=True),
                head.splitlines(keepends=True),
                fromfile="README.md",
                tofile="README.md",
                n=0,
            )
        )
        self.assertEqual(MODULE.get_new_readme_entries_from_diff(diff, base, head), [])


class PublishOpenPrChecksTests(unittest.TestCase):
    def setUp(self) -> None:
        publisher_path = (
            Path(__file__).resolve().parents[1] / "scripts/publish-open-pr-checks.py"
        )
        spec = importlib.util.spec_from_file_location("publish_open_pr_checks", publisher_path)
        assert spec and spec.loader
        self.publisher = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = self.publisher
        spec.loader.exec_module(self.publisher)

    def test_passing_score_does_not_recommend_missing_source_ci(self) -> None:
        result = {
            "pr_number": 12,
            "state": "scan",
            "title": "Add example plugin",
            "author_login": "octocat",
            "contributions": [
                {"owner": "example", "repo": "plugin", "scanner_ci": "not_detected"},
            ],
        }
        conclusion, title, summary = self.publisher.check_summary(result, {12: ["success"]})
        self.assertEqual(conclusion, "success")
        self.assertEqual(title, "Centralized score threshold passed")
        comment = self.publisher.remediation_comment(
            result,
            conclusion,
            title,
            summary,
            "https://example.test/run",
        )
        self.assertTrue(comment.startswith("## ✅ Plugin scan passed"))
        self.assertIn("cleared the 75-point listing threshold", comment)
        self.assertNotIn("No score produced", comment)
        self.assertNotIn("Re-scan after fixing", comment)
        self.assertIn("Scanner CI is optional for listing", comment)
        self.assertTrue(comment.endswith("\n" + self.publisher.COMMENT_MARKER))

    def test_failed_source_scan_requires_resolution(self) -> None:
        result = {
            "pr_number": 12,
            "state": "scan",
            "title": "Add example plugin",
            "author_login": "octocat",
        }
        conclusion, title, summary = self.publisher.check_summary(
            result,
            {12: ["failure"]},
        )
        self.assertEqual(conclusion, "failure")
        self.assertEqual(title, "Centralized scan did not pass")
        self.assertIn("job conclusion alone cannot distinguish", summary)
        self.assertIn("advisory", summary.lower())
        comment = self.publisher.remediation_comment(
            result,
            conclusion,
            title,
            summary,
            "https://example.test/run",
        )
        self.assertTrue(comment.startswith("## ⚠️ Plugin scan did not produce a score"))
        self.assertIn("A failed job alone does not mean your plugin scored below 75", comment)
        self.assertIn("Re-scan after fixing", comment)
        self.assertIn("scan-findings-pr-12-", comment)
        self.assertNotIn("\n\n\n", comment)
        self.assertTrue(comment.endswith("\n" + self.publisher.COMMENT_MARKER))

    def test_low_score_with_missing_ci_gets_conditional_optional_guidance(self) -> None:
        result = {
            "pr_number": 12,
            "state": "scan",
            "title": "Add example plugin",
            "author_login": "octocat",
            "contributions": [
                {"owner": "example", "repo": "plugin", "scanner_ci": "not_detected"},
            ],
        }
        _conclusion, title, summary = self.publisher.check_summary(result, {12: ["failure"]})
        comment = self.publisher.remediation_comment(
            result, "failure", title, summary, "https://example.test/run"
        )

        self.assertIn("⚠️ No score produced", comment)
        self.assertIn("Add the scanner to your repository (recommended)", comment)
        self.assertIn("ai-plugin-scanner-action@", comment)
        self.assertIn("pipx run --spec plugin-scanner plugin-scanner scan . --min-score 75", comment)
        self.assertNotIn("/new/", comment)
        self.assertIn("Scanner CI is optional for listing", comment)
        self.assertTrue(comment.endswith("\n" + self.publisher.COMMENT_MARKER))

    def test_scan_passed_title_is_used_when_jobs_succeed(self) -> None:
        conclusion, title, _summary = self.publisher.check_summary(
            {
                "pr_number": 12,
                "state": "scan",
                "title": "Add example plugin",
            },
            {12: ["success", "success"]},
        )
        self.assertEqual(conclusion, "success")
        self.assertEqual(title, "Centralized score threshold passed")

    def test_comment_updater_replaces_the_prior_marker_comment(self) -> None:
        calls: list[tuple[str, str]] = []

        def fake_github_api(_repository: str, path: str, _token: str, **kwargs: object) -> object:
            calls.append((str(kwargs.get("method", "GET")), path))
            if path.startswith("/issues/") and path.endswith("/comments"):
                return {"id": 99}
            return {}

        result = {
            "pr_number": 12,
            "state": "scan",
            "title": "Add example plugin",
            "author_login": "octocat",
        }
        with patch.object(self.publisher, "github_api", side_effect=fake_github_api), patch.object(
            self.publisher,
            "list_issue_comments",
            return_value=[
                {
                    "id": 44,
                    "body": "<!-- awesome-ai-plugins-contribution-gate -->\nRequired scanner CI is missing.",
                }
            ],
        ):
            self.publisher.upsert_remediation_comment(
                "hashgraph-online/awesome-ai-plugins",
                result,
                "success",
                "scan unavailable",
                "HOL centralized scan could not run.",
                "https://example.test/run",
                "token",
            )
        self.assertEqual(calls, [("PATCH", "/issues/comments/44")])
        self.assertNotIn(("POST", "/issues/12/comments"), calls)

    def test_success_posts_one_owner_handoff_comment_for_listing(self) -> None:
        calls: list[tuple[str, str]] = []
        bodies: list[str] = []

        def fake_github_api(_repository: str, path: str, _token: str, **kwargs: object) -> object:
            calls.append((str(kwargs.get("method", "GET")), path))
            payload = kwargs.get("payload")
            if isinstance(payload, dict):
                bodies.append(str(payload.get("body", "")))
            if path == "/issues/12/comments":
                return {"id": 99}
            return {}

        result = {
            "pr_number": 12,
            "state": "scan",
            "title": "Add example plugin",
            "author_login": "octocat",
            "contributions": [
                {"owner": "example", "repo": "plugin", "scanner_ci": "not_detected"},
            ],
        }
        with patch.object(self.publisher, "github_api", side_effect=fake_github_api), patch.object(
            self.publisher,
            "list_issue_comments",
            return_value=[],
        ):
            self.publisher.upsert_remediation_comment(
                "hashgraph-online/awesome-ai-plugins",
                result,
                "success",
                "scan passed",
                "Catalog validation passed.",
                "https://example.test/run",
                "token",
            )
        self.assertEqual(calls, [("POST", "/issues/12/comments")])
        self.assertEqual(len(bodies), 1)
        self.assertIn(self.publisher.HANDOFF_HEADING, bodies[0])

    def test_success_without_listing_does_not_post_a_new_comment(self) -> None:
        calls: list[tuple[str, str]] = []

        def fake_github_api(_repository: str, path: str, _token: str, **kwargs: object) -> object:
            calls.append((str(kwargs.get("method", "GET")), path))
            return {}

        result = {
            "pr_number": 12,
            "state": "success",
            "title": "Add example plugin",
            "author_login": "octocat",
            "contributions": [],
        }
        with patch.object(self.publisher, "github_api", side_effect=fake_github_api), patch.object(
            self.publisher,
            "list_issue_comments",
            return_value=[],
        ):
            self.publisher.upsert_remediation_comment(
                "hashgraph-online/awesome-ai-plugins",
                result,
                "success",
                "scan passed",
                "Catalog validation passed.",
                "https://example.test/run",
                "token",
            )
        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
