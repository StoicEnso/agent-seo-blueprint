import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / "references/audit-log/2026-12-11-uber-vibe-staged-seo-workflows.md"
PLAYBOOK = ROOT / "references/playbooks/maintenance/content-opportunity-audit-and-measurement.md"


class UberVibeStagingDocsTest(unittest.TestCase):
    def test_primary_and_secondary_sources_are_distinguished(self):
        text = CASE.read_text(encoding="utf-8")
        self.assertIn("https://www.uber.com/us/en/blog/ai-vibe-coding/", text)
        self.assertIn("https://x.com/vishalsingh2972/status/2131109397900501073", text)
        self.assertIn("not independent evidence", text)
        self.assertIn("not a public SEO deployment system", text)
        self.assertIn("not a ranking signal", text)

    def test_review_route_reaches_the_case_study(self):
        playbook = PLAYBOOK.read_text(encoding="utf-8")
        self.assertIn(PLAYBOOK.name, (ROOT / "workflows/monitoring.md").read_text(encoding="utf-8"))
        link = "../../audit-log/2026-12-11-uber-vibe-staged-seo-workflows.md"
        self.assertIn(f"]({link})", playbook)
        self.assertEqual((PLAYBOOK.parent / link).resolve(), CASE.resolve())

    def test_staging_does_not_expand_write_authority(self):
        section = PLAYBOOK.read_text(encoding="utf-8").split("### Optional staged verification", 1)[1].split("\n##", 1)[0]
        for phrase in (
            "no production write credentials",
            "exact staged revision",
            "keep the preview private",
            "A passing test is not permission to publish",
            "a stale revision",
            "stop at draft",
            "live revision",
            "+28-day and +56-day measurement",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.casefold(), section.casefold())
