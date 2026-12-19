import csv
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / 'references/postiz-marketplace-aeo.md'


class PostizMarketplaceAeoDocsTests(unittest.TestCase):
    def test_existing_skill_routes_first_and_ongoing_audits(self):
        for path in ('SKILL.md', 'references/aeo-operations.md',
                     'workflows/geo-audit.md', 'workflows/monitoring.md'):
            with self.subTest(path=path):
                self.assertIn(GUIDE.name, (ROOT / path).read_text())
        guide = GUIDE.read_text()
        for case in ('First audit', 'Ongoing audit', 'no generally open self-service route',
                     'claude.com/docs/connectors/building/submission', 'checked_no_match',
                     'do not design a credential-forwarding proxy'):
            self.assertIn(case, guide)

    def test_worksheet_is_draft_only_and_observation_stages_are_distinct(self):
        with (ROOT / 'assets/postiz-marketplace-aeo-review.csv').open(newline='') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([r['row_type'] for r in rows], ['blank', 'example_synthetic'])
        for row in rows:
            self.assertNotIn(None, row)
            self.assertNotIn(None, row.values())
            self.assertEqual(row['approval_state'], 'NOT_APPROVED')
            for key in ('discovery_state', 'listing_state', 'badge_state',
                        'connect_state', 'onboarding_cohort', 'first_task_state'):
                self.assertIn(key, row)
        self.assertEqual(rows[1]['discovery_state'], 'not_checked')
        self.assertEqual(rows[1]['first_task_state'], 'not_tested')

    def test_transcript_decisions_cover_the_clip_in_order(self):
        guide = GUIDE.read_text()
        rows = re.findall(r"^\| (\d\d:\d\d)–(?:\d\d:\d\d|end) \|.*$", guide, re.M)
        self.assertEqual(rows, ['00:00', '00:54', '02:08', '03:43', '04:30', '05:26', '06:14'])
        for point in ('2128458618349760786', '2128529339432186064', '$6M ARR',
                      'repeated DMs and tagging', 'does not prove open intake',
                      'not a backlink campaign', 'Exclude synthetic tests', 'unknown fees are not free'):
            with self.subTest(point=point):
                self.assertIn(point, guide)

    def test_review_template_records_route_cost_window_and_repeat_context(self):
        with (ROOT / 'assets/postiz-marketplace-aeo-review.csv').open(newline='') as f:
            _, example = list(csv.DictReader(f))
        self.assertEqual(example['cost_or_unknown'], 'unknown')
        self.assertEqual(example['observed_recommendation_state'], 'not_checked')
        self.assertTrue(example['route_checked_date'])
        self.assertTrue(example['review_due_or_trigger'])
        self.assertIn('If there is no approved cadence, stop at the baseline', GUIDE.read_text())
