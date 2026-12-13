import csv
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class MacPip(unittest.TestCase):
    def setUp(self):
        with (ROOT / 'assets/macpip-priority.csv').open() as f:
            self.rows = list(csv.DictReader(f))

    def test_exact_source_and_queue(self):
        hosts = ('twelve.tools fazier.com neeed.directory thesaasdir.com indielineup.com '
                 'saaslineup.com themicrosaasdir.com vibecodinglist.com verifieddr.com '
                 'tools.launchllama.co smollaunch.com launchit.fast').split()
        self.assertEqual(len(self.rows), 12)
        self.assertEqual({r['domain'] for r in self.rows}, set(hosts))
        for rank, row in enumerate(self.rows, 1):
            self.assertEqual(int(row['queue_order']), rank)
            self.assertEqual(row['priority'], 'P0')
            self.assertEqual(row['status'], 'UNVERIFIED_SOURCE_LEAD')
            self.assertEqual(hosts[int(row['source_order']) - 1], row['domain'])
            for field in ('entry_point', 'terms_url', 'source_example', 'macpip_footer_href'):
                self.assertEqual(urlsplit(row[field]).hostname, row['domain'])
            self.assertNotIn('macpip', row['entry_point'])

    def test_no_assumed_backlink(self):
        self.assertEqual(sum(bool(r['macpip_return_href']) for r in self.rows), 9)
        self.assertEqual(sum(r['badge_condition'] != 'RECHECK' for r in self.rows), 8)
        by_host = {r['domain']: r for r in self.rows}
        self.assertIn('noindex,nofollow', by_host['smollaunch.com']['page_robots'])
        self.assertEqual(by_host['neeed.directory']['badge_condition'], 'FOLLOW_CONDITIONAL')

    def test_discovery(self):
        for path in ('SKILL.md', 'workflows/authority-and-links.md', 'CHANGELOG.md',
                     'references/playbooks/authority/directory-submissions.md'):
            text = (ROOT / path).read_text()
            self.assertIn('macpip.md', text)
            self.assertIn('macpip-priority.csv', text)
