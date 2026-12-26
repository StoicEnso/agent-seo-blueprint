import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ClaudeExploreProfileDocsTests(unittest.TestCase):
    def test_surface_and_search_evidence_stay_separate(self):
        text = (ROOT / 'references/playbooks/authority/hosted-publishing-experiments.md').read_text(encoding='utf-8')
        section = text.split('## Claude Explore and public profile links', 1)[1].split('## Decision:', 1)[0]
        for phrase in ('REJECT_FOR_LINK_EQUITY', '2130967612334956742', 'claude.ai/u/delasy', 'noindex, nofollow', 'were not verified', 'Anthropic picks', 'Your org', 'Editing links requires a paid plan', 'terms acceptance', 'After separate publication approval', 'remains useful without the link'):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, section)

    def test_authority_workflow_routes_to_existing_playbook(self):
        text = (ROOT / 'workflows/authority-and-links.md').read_text(encoding='utf-8')
        self.assertIn('hosted-publishing-experiments.md', text)
        self.assertIn('a website field is not curated Explore placement', text)
        self.assertIn('separately approved referral pilot', text)
