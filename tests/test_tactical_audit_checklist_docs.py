from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LINK = "../references/tactical-audit-checklist.md"


class TacticalAuditChecklistDocsTest(unittest.TestCase):
    def test_existing_workflows_point_to_the_same_checklist(self):
        for name in ("geo-audit", "full-master-plan", "monitoring", "authority-and-links"):
            with self.subTest(workflow=name):
                file = ROOT / "workflows" / (name + ".md")
                self.assertIn(LINK, file.read_text())
                self.assertTrue((file.parent / LINK).is_file())

    def test_safety_and_measurement_boundaries(self):
        text = (ROOT / "references/tactical-audit-checklist.md").read_text()
        for phrase in ("No new scheduler", "not checked", "official application route",
                       "do not connect, collect keys", "Read-only leads", "first successful task",
                       "causal attribution", "2128458618349760786", "2128113094702370816"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)
