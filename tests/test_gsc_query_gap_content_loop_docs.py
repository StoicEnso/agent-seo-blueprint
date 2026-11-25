import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class GscQueryGapContentLoopDocsTest(unittest.TestCase):
    def test_playbook_preserves_gap_taxonomy_and_honesty_guards(self):
        text = (ROOT / "references/playbooks/maintenance/gsc-query-gap-content-loop.md").read_text(encoding="utf-8")
        required = [
            "MISSING_CONTENT",
            "INTENT_MISMATCH",
            "CANNIBALIZATION_CTR",
            "HISTORICAL_ONLY",
            "a FLOOR, not the property total",
            "never fabricate earlier data",
            "Do not create a duplicate page",
            "Drafts only",
            "NOT RECEIVED",
            "current final window",
        ]
        for phrase in required:
            self.assertIn(phrase, text)

    def test_router_and_workflows_are_wired(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        monitoring = (ROOT / "workflows/monitoring.md").read_text(encoding="utf-8")
        gsc = (ROOT / "references/integrations/gsc.md").read_text(encoding="utf-8")
        for text in (skill, monitoring, gsc):
            self.assertIn("gsc-query-gap-content-loop.md", text)
        self.assertIn("gsc-query-gap.json", monitoring)

    def test_source_claims_are_narrowed(self):
        audit = (ROOT / "references/audit-log/2026-11-25-gsc-query-gap-content-loop.md").read_text(encoding="utf-8")
        self.assertIn("not independently controlled or transferable benchmarks", audit)
        self.assertIn("No automatic publication", audit)
        self.assertIn("rejected for this skill", audit)


if __name__ == "__main__":
    unittest.main()
