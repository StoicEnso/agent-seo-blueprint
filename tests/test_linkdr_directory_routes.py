import csv
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SUPPLEMENT = 'linkdr-directory-route-supplement.csv'
SOURCE = 'https://linkdr.com/resources/directories'


def load(name):
    with (ROOT / 'assets' / name).open(newline='', encoding='utf-8') as file:
        return list(csv.DictReader(file))


def route(url):
    parts = urlsplit(url)
    return (parts.hostname.removeprefix('www.'), parts.path.rstrip('/'), parts.query)


class LinkDRDirectoryRoutesTests(unittest.TestCase):
    def test_signed_in_catalog_is_discovery_only(self):
        rows = [r for r in load('directory-discovery-sources.csv') if r['source_url'] == SOURCE]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['observed_candidate_count'], '861')
        self.assertEqual(rows[0]['verification_status'], 'DISCOVERY_SOURCE_ONLY')

    def test_retained_routes_are_unique_dated_and_not_backlinks(self):
        rows = load(SUPPLEMENT)
        self.assertTrue(rows)
        for field in ('listing_url', 'submission_route'):
            self.assertEqual(len({route(r[field]) for r in rows}), len(rows))
        for row in rows:
            for field in ('listing_url', 'submission_route', 'evidence_url'):
                url = urlsplit(row[field])
                self.assertEqual(url.scheme, 'https')
                self.assertTrue(url.hostname)
                self.assertNotIn('ref=', url.query)
            self.assertEqual(row['status'], 'ROUTE_DOCUMENTED_ONLY')
            self.assertEqual(row['public_link_status'], 'not_verified')
            self.assertTrue(row['verified_at'] and row['eligibility'])
        self.assertTrue({row['destination'].casefold() for row in rows}.isdisjoint(
            row['candidate_name'].casefold() for row in load('startup-backlink-candidates.csv')
        ))

    def test_supplement_is_linked_from_the_existing_intake(self):
        playbook = ROOT / 'references/playbooks/authority/startup-backlink-directory-submissions.md'
        self.assertIn(f'../../../assets/{SUPPLEMENT}', playbook.read_text(encoding='utf-8'))
        self.assertTrue((playbook.parent / f'../../../assets/{SUPPLEMENT}').is_file())
