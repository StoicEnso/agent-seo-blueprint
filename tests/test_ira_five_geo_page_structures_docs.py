import csv
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / 'references/ira-five-geo-page-structures.md'


class IraFiveGeoPageStructuresDocsTest(unittest.TestCase):
    def test_all_five_source_slides_and_wireframes_are_covered(self):
        text = GUIDE.read_text()
        self.assertIn('2128160414991290683', text)
        self.assertEqual(re.findall(r'^## (0[1-5]) —', text, re.M), ['01', '02', '03', '04', '05'])
        self.assertEqual(re.findall(r'^\| \[(0[1-5])\]\(https://pbs\.twimg\.com/', text, re.M),
                         ['01', '02', '03', '04', '05'])
        self.assertEqual(text.count('**Wireframe:**'), 5)
        self.assertEqual(text.count('**Check:**'), 5)

    def test_existing_workflows_reach_the_guide(self):
        for path in ('references/aeo-operations.md', 'workflows/geo-audit.md',
                     'workflows/content-production.md', 'workflows/category-citation-loop.md',
                     'workflows/monitoring.md'):
            with self.subTest(path=path):
                file = ROOT / path
                link = re.search(r'\]\(([^)#]*ira-five-geo-page-structures\.md)', file.read_text())
                self.assertIsNotNone(link)
                self.assertEqual((file.parent / link[1]).resolve(), GUIDE)
        self.assertTrue((GUIDE.parent / '../assets/ira-five-geo-page-audit.csv').is_file())

    def test_source_results_and_provider_limits_are_not_rules(self):
        text = GUIDE.read_text()
        for phrase in ('4/4 versus 1/6', '690 Copilot citations', 'tiny reported comparison',
                       'not a complete log of ChatGPT searches', 'unknown, not zero',
                       'not an indexing guarantee', 'not what all AI crawlers necessarily see',
                       'each need separate exact approval', 'not an execution queue'):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_worksheet_covers_all_intents_without_live_data_or_approval(self):
        with (ROOT / 'assets/ira-five-geo-page-audit.csv').open(newline='') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(rows[0]['row_type'], 'blank')
        self.assertEqual([r['intent'] for r in rows[1:]],
                         ['buyer', 'switch', 'brand', 'category', 'how_to'])
        for row in rows:
            self.assertNotIn(None, row)
            self.assertNotIn(None, row.values())
            self.assertEqual(row['approval_state'], 'DRAFT_RESEARCH_ONLY')
        for row in rows[1:]:
            self.assertEqual(row['row_type'], 'example_synthetic')
            self.assertTrue(row['canonical_owner_url'].startswith('https://example.com/'))
            self.assertEqual(row['provider_baseline_ref'], 'not_checked')
