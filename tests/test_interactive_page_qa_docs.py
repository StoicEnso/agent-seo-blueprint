from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "references/interactive-page-qa.md"
GUIDE_TEXT = GUIDE.read_text(encoding="utf-8")


class InteractivePageQADocs(unittest.TestCase):
    def test_existing_site_audit_routes_the_optional_check(self):
        workflow = (ROOT / "workflows/site-audit.md").read_text(encoding="utf-8")
        self.assertIn("../references/interactive-page-qa.md", workflow)
        self.assertIn("optional pass read-only in production", workflow)
        for path in re.findall(r"\]\((\.\./[^)]+)\)", GUIDE_TEXT):
            self.assertTrue((GUIDE.parent / path).is_file(), path)

    def test_audit_checks_tasks_and_fallbacks(self):
        for term in ("Information scent", "progressive disclosure", "Perceived latency",
                     "Optimistic UI", "graceful degradation", "not checked", "reduced-motion",
                     "show pending until the service confirms success", "matched retest"):
            self.assertIn(term, GUIDE_TEXT)

    def test_game_concepts_and_source_claims_stay_out_of_rankings(self):
        for text in ("2128224903812006072", "2129076297951322265", "coyote time", "hitstop",
                     "not wording in Ziwen’s post", "None of these terms is a ranking factor"):
            self.assertIn(text, GUIDE_TEXT)

    def test_audit_does_not_authorize_changes(self):
        self.assertIn("authorized private preview or test fixture using synthetic data", GUIDE_TEXT)
        self.assertIn("An audit does not authorize implementation", GUIDE_TEXT)


if __name__ == "__main__":
    unittest.main()
