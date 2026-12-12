import csv
import unittest
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'https://productsfarm.com/directories'


def rows(name):
    with (ROOT / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


class ProductsFarmTests(unittest.TestCase):
    def setUp(self):
        self.coverage = rows('references/productsfarm-coverage-20261212.csv')
        self.leads = rows('assets/productsfarm-leads-20261212.csv')

    def test_source_registration(self):
        source, = [r for r in rows('assets/directory-discovery-sources.csv') if r['source_url'] == SOURCE]
        self.assertEqual(source['verification_status'], 'DISCOVERY_SOURCE_ONLY')
        self.assertEqual(int(source['observed_candidate_count']), len(self.coverage))

    def test_each_record_once(self):
        self.assertEqual([int(r['source_position']) for r in self.coverage], list(range(1, 135)))
        self.assertEqual(len({r['source_domain'] for r in self.coverage}), 134)
        self.assertEqual(Counter(r['decision'] for r in self.coverage), {
            'DOMAIN_MATCH': 128, 'SAME_SERVICE': 1, 'SHARED_VENDOR_ROUTE': 1,
            'NAME_REVIEW': 1, 'NEW_HELD': 3})
        for row in self.coverage:
            self.assertEqual(bool(row['prior_evidence']), row['decision'] != 'NEW_HELD')

    def test_aliases_are_not_new_candidates(self):
        by_domain = {r['source_domain']: r['decision'] for r in self.coverage}
        self.assertEqual(by_domain['startuplist.ing'], 'NAME_REVIEW')
        self.assertEqual(by_domain['secure.linkcentre.com'], 'SAME_SERVICE')
        self.assertEqual(by_domain['slashdot.org'], 'SHARED_VENDOR_ROUTE')
        new = {domain for domain, decision in by_domain.items() if decision == 'NEW_HELD'}
        self.assertEqual(new, {'awesome.tools', 'thelaunchdirectory.com', 'zivarolaunch.com'})
        self.assertCountEqual([row['canonical_domain'] for row in self.leads], new)

    def test_no_inferred_eligibility(self):
        for row in self.leads:
            self.assertEqual(row['source_url'], SOURCE)
            self.assertEqual(urlsplit(row['source_entry_url']).hostname, row['canonical_domain'])
            self.assertEqual(row['verification_status'], 'UNVERIFIED_SOURCE_LEAD')
            self.assertEqual(row['submission_url'], '')
            self.assertEqual(row['link_attribute'], 'unknown')
            self.assertEqual(row['public_indexable'], 'unknown')
            self.assertTrue(row['next_check'])
            if row['canonical_domain'] == 'awesome.tools':
                self.assertEqual(row['hold'], 'RECIPROCAL_HOLD')
                self.assertIn('badge', row['observed_evidence'])
            else:
                self.assertEqual(row['hold'], 'ROUTE_HOLD')
                self.assertIn('403', row['observed_evidence'])
