import importlib.util
import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "post_guard_extension_guide", ROOT / "scripts/post-guard-extension-guide.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

TEMPLATE = (ROOT / ".github/pull_request_template.md").read_text(encoding="utf-8")
CHECKED = TEMPLATE.replace("- [ ] Send me", "- [x] Send me")
FILES = [{"filename": "README.md", "patch": "@@ -1 +1,2 @@\n - [A](https://github.com/a/a) - A.\n"
          "+- [Zardix](https://github.com/ZardixHQ/Zardix_MCP) - Prices."}]


class GuardExtensionGuideTests(unittest.TestCase):
    def send(self, comments=(), **changes):
        pull = {"number": 7, "state": "open", "body": CHECKED, "user": {"login": "maker"}, **changes}
        posted = []

        def api(_repository, path, _token, *, method="GET", payload=None):
            if method == "POST":
                posted.append((path, payload["body"]))
                return {}
            return list(comments) if "/comments" in path else FILES

        with patch.object(MODULE.GITHUB, "github_api", side_effect=api), redirect_stdout(io.StringIO()):
            MODULE.send_guide("org/catalog", pull, "token")
        return posted

    def test_template_checkbox_controls_the_request(self):
        self.assertFalse(MODULE.guide_requested(TEMPLATE))
        self.assertTrue(MODULE.guide_requested(CHECKED))
        self.assertTrue(MODULE.guide_requested(CHECKED.replace("\n", "\r\n").replace("[x]", "[X]")))
        self.assertFalse(MODULE.guide_requested(TEMPLATE.replace("- [ ] I have", "- [x] I have")))
        self.assertFalse(MODULE.guide_requested(None))

    def test_checked_box_posts_a_guide_for_the_listed_project(self):
        [(path, body)] = self.send()
        self.assertEqual(path, "/issues/7/comments")
        self.assertIn("@maker, here is the guide", body)
        self.assertIn("--slug zardix-mcp ", body)
        self.assertIn("--homepage https://github.com/ZardixHQ/Zardix_MCP ", body)

    def test_unchecked_or_abandoned_requests_stay_quiet(self):
        self.assertEqual(self.send(body=TEMPLATE), [])
        self.assertEqual(self.send(state="closed", merged_at=None), [])
        self.assertEqual(len(self.send(state="closed", merged_at="2026-01-01T00:00:00Z")), 1)

    def test_only_the_workflow_reply_prevents_a_second_guide(self):
        reply = {"body": MODULE.COMMENT_MARKER, "user": {"login": MODULE.BOT_LOGIN}}
        self.assertEqual(self.send([reply]), [])
        self.assertEqual(len(self.send([{**reply, "user": {"login": "someone"}}])), 1)

    def test_moved_listings_and_unsafe_links_are_not_used(self):
        patch_text = ("-- [Old](https://github.com/old/old) - Old.\n+- [Old](https://github.com/old/old) - New text.\n"
                      "+- [Bad](https://github.com/bad/$(id)) - Bad.\n+- [New](https://github.com/new/new.git) - New.")
        self.assertEqual(MODULE.listed_repositories([{"filename": "README.md", "patch": patch_text}]), [("new", "new")])

    def test_guide_works_without_a_listing(self):
        body = MODULE.guide_comment("bad login", [])
        self.assertIn("Here is the guide you requested for your project", body)
        self.assertIn("--slug your-repo ", body)


if __name__ == "__main__":
    unittest.main()
