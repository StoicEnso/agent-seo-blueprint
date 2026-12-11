import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEXT = (ROOT / "references/query-fanout-checking.md").read_text(encoding="utf-8")
SECTION = TEXT.split("### Draft an answer for the existing page first", 1)[1].split("\n## 5.", 1)[0]


class AnswerFirstFanoutDocsTest(unittest.TestCase):
    def test_existing_page_and_reader_come_first(self):
        for phrase in ("answer when the evidence supports one", "editorial default, not a ranking rule",
                       "exception in the opening", "Update the existing page", "illustrative, not observed"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, SECTION)

    def test_provider_claims_and_submissions_are_bounded(self):
        for phrase in ("developers.google.com/search/docs/fundamentals/ai-optimization-guide",
                       "separate surfaces", "not proof of indexing or citation", "does not authorize submission"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, SECTION)

    def test_drafting_does_not_change_fanout_evidence_rules(self):
        self.assertIn("Never merge them into observed query counts", TEXT)
        self.assertIn("versioned buyer question", SECTION)
        self.assertIn("separately from traffic and conversions", SECTION)
        self.assertIn("does not establish that the wording caused a citation", SECTION)
