import csv
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REVIEW = 'assets/aayan-kanisshka-directory-review-20261213.csv'


def read_rows(path):
    with (ROOT / path).open(encoding='utf-8', newline='') as handle:
        return list(csv.DictReader(handle))


class DirectoryReviewTests(unittest.TestCase):
    def setUp(self):
        rows = read_rows(REVIEW)
        self.sites = {r['source_destination']: r for r in rows}
        self.assertEqual(len(rows), 66)
        self.assertEqual(len(self.sites), 66)

    def test_positions_and_duplicate(self):
        rows = self.sites.values()
        for field, count in [('aayan_row', 50), ('kanisshka_row', 17)]:
            self.assertEqual(sorted(int(r[field]) for r in rows if r[field]),
                             list(range(1, count + 1)))
        self.assertEqual([(r['source_destination'], r['aayan_row'], r['kanisshka_row'])
                          for r in rows if r['aayan_row'] and r['kanisshka_row']],
                         [('linkcentre.com', '38', '2')])
        for r in rows:
            self.assertEqual(bool(r['kanisshka_row']), bool(r['kanisshka_dr_unverified']))

    def test_no_promotions_or_silent_aliases(self):
        self.assertEqual(Counter(r['match'] for r in self.sites.values()),
                         {'HOST_MATCH': 63, 'REDIRECT_ALIAS': 1,
                          'PARKED_HOLD': 1, 'UNAVAILABLE_HOLD': 1})
        for dest, r in self.sites.items():
            self.assertEqual(r['verification_status'], 'UNVERIFIED_SOURCE_LEAD')
            self.assertTrue(r['prior_review_or_hold'])
            if dest in ('tools.launchllama.com', 'upplaunch.com'):
                self.assertFalse(r['matched_host'] or r['prior_evidence'])
                self.assertEqual(r['prior_review_or_hold'], 'NO_USABLE_ROUTE')
            else:
                self.assertTrue(r['prior_evidence'])
                self.assertEqual(r['matched_host'], 'tinystartups.com' if dest ==
                                 'tinystartups.co' else dest.split('/')[0])
        self.assertIn('PAID', self.sites['tinystartups.co']['prior_review_or_hold'])
        self.assertIn('EXCHANGE', self.sites['productsfarm.com']['prior_review_or_hold'])
        self.assertIn('COMMUNITY', self.sites['reddit.com/r/SaaS']['prior_review_or_hold'])

    def test_registry_and_playbooks(self):
        registry = read_rows('assets/directory-discovery-sources.csv')
        for post, count in [('2131735336867016944', '50'), ('2131790637624365272', '17')]:
            matches = [r for r in registry if r['source_url'].endswith('/' + post)]
            self.assertEqual(len(matches), 1)
            self.assertEqual(matches[0]['observed_candidate_count'], count)
            self.assertEqual(matches[0]['verification_status'], 'DISCOVERY_SOURCE_ONLY')
        for prefix in ('', 'startup-backlink-'):
            doc = ROOT / 'references/playbooks/authority' / (prefix + 'directory-submissions.md')
            self.assertIn('../../../' + REVIEW, doc.read_text(encoding='utf-8'))
