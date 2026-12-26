import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / 'references/playbooks/content/search-console-first-article-writing.md'
BRIEF = ROOT / 'assets/search-console-article-brief.md'
WORKFLOW = ROOT / 'workflows/content-production.md'
GOOGLE = ROOT / 'references/playbooks/foundations/google-generative-ai-search-official.md'


class SearchConsoleArticleGuideTest(unittest.TestCase):
    def test_workflow_routes_only_requested_drafts_and_keeps_approval(self):
        text = WORKFLOW.read_text()
        start = text.index('8. **(Article drafts only)')
        guide = 'search-console-first-article-writing.md'
        self.assertNotIn(guide, text[:start])
        self.assertIn('the user must have asked for an article draft', text[start:])
        self.assertIn(guide, text[start:])
        self.assertIn('no more than twice', text[start:])
        self.assertIn('never loop indefinitely or publish', text[start:])

    def test_decisions_and_evidence_boundaries(self):
        text = GUIDE.read_text()
        for phrase in ('Keep it;', 'Refresh it.', 'distinct reader task',
                       'hold the new-URL recommendation', 'Missing rows are not proof',
                       'or attribute property-level data to a page', 'verified inventory',
                       'GSC not available', 'no required link count', 'do not invent anecdotes',
                       'cannot generate first-hand experience or approve publication'):
            self.assertIn(phrase, text)
        for phrase in ('Reader reason', 'Evidence type', 'Freshness check', 'human review'):
            self.assertIn(phrase, BRIEF.read_text())

    def test_google_primary_source_and_live_relative_targets(self):
        source = 'https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality'
        for file in (GUIDE, GOOGLE):
            text = file.read_text()
            self.assertIn(source, text)
            self.assertIn('rank for the original wording', text)
            for dest in re.findall(r'\]\((\.{1,2}/[^)]+|agent-article-production-qa\.md)\)', text):
                self.assertTrue((file.parent / dest).is_file(), (file, dest))
