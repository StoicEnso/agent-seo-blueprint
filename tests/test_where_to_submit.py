import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / 'assets/where-to-submit-20261212.csv'
META = json.loads(LEDGER.with_suffix('.json').read_text(encoding='utf-8'))
with LEDGER.open(encoding='utf-8', newline='') as stream:
    ROWS = list(csv.DictReader(stream))
BY_ID = {r['source_id']: r for r in ROWS}


def run_cli(*args):
    return subprocess.run([sys.executable, '-I', str(ROOT / 'scripts/where_to_submit.py'), *args],
                          capture_output=True, text=True, timeout=15)


class DirectorySnapshot(unittest.TestCase):
    def test_complete_source_and_unique_routes(self):
        self.assertEqual(len(ROWS), 1398)
        for field in ('source_id', 'source_line', 'identity_key', 'source_url'):
            self.assertEqual(len({r[field] for r in ROWS}), 1398)
        self.assertEqual(hashlib.sha256(LEDGER.read_bytes()).hexdigest(), META['rows_sha256'])
        self.assertEqual(sum(r['identity_key'].startswith('reddit.com/r/') for r in ROWS), 19)
        self.assertEqual(sum(r['identity_key'].startswith('tally.so/r/') for r in ROWS), 3)

    def test_discovery_only(self):
        for r in ROWS:
            self.assertEqual(r['verification_status'], 'UNVERIFIED_SOURCE_LEAD')
            self.assertTrue(r['next_check'])
            self.assertTrue(r['source_record'].startswith('https://submitmystartup.com/'))
            self.assertIn(urlsplit(r['source_url']).scheme, ('https', 'http'))
            self.assertFalse(any(re.search(r'^\s*[+@=\-]|[\r\n\t]', v) for v in r.values()))
            self.assertEqual(r['coverage'] == 'MISSING', not r['existing_evidence'])
            if r['coverage'] == 'PENDING':
                pr = re.match(r'PR #(\d+):', r['existing_evidence'])
                self.assertIn(pr.group(1), META['open_pr_heads'])
            if r['coverage'] == 'MAIN':
                self.assertTrue(r['existing_evidence'].startswith('main:'))

    def test_balanced_reconciliation(self):
        for field in ('coverage', 'source_state', 'source_free', 'review_lane'):
            self.assertEqual(Counter(r[field] for r in ROWS), META['counts'][field])
        gaps = [r for r in ROWS if r['coverage'] == 'MISSING']
        self.assertEqual(len(gaps), 1014)
        self.assertEqual(sum(r['source_state'] == 'live' for r in gaps), 742)
        self.assertEqual(Counter(r['review_lane'] for r in gaps), META['counts']['missing_by_lane'])
        self.assertEqual(sum(r['coverage'] == 'REVIEW' for r in ROWS), 67)

    def test_hold_cases(self):
        self.assertEqual(sum(r['review_lane'] == 'PROBLEM' for r in ROWS), 309)
        for r in ROWS:
            self.assertEqual(r['source_state'] != 'live', r['review_lane'] == 'PROBLEM')
            if r['source_free'] == 'No':
                self.assertEqual(r['review_lane'], 'PAID')
            if r['source_free'] == 'Unknown' and r['source_state'] == 'live':
                self.assertEqual(r['review_lane'], 'PRICE_UNKNOWN')
        for key in ('faslaunch', 'launchory', 'aitoolshunt', 'open-source-alternatives', 'indie-deals'):
            self.assertEqual(BY_ID[key]['coverage'], 'REVIEW')
        self.assertEqual(BY_ID['agentmrr']['review_lane'], 'SENSITIVE')
        self.assertEqual(BY_ID['viberank']['review_lane'], 'EXCHANGE')

    def test_filter(self):
        result = json.loads(run_cli('--limit', '100').stdout)
        self.assertEqual(len(result['rows']), 86)
        for r in result['rows']:
            self.assertEqual((r['coverage'], r['review_lane'], r['source_free'], r['source_state']),
                             ('MISSING', 'FREE_CHECK', 'Yes', 'live'))
            self.assertFalse(r['prior_restrictions'])
            self.assertFalse(re.search(r'(badge|engagement|revenueProof):required', r['source_requirements']))
        target = json.loads(run_cli('--product', 'ai-tools', '--audience', 'b2b', '--stage', 'released').stdout)
        self.assertTrue(target['rows'])
        for r in target['rows']:
            self.assertIn(r['source_audience'], ('any', 'b2b'))
            self.assertTrue(r['source_products'] == 'any' or 'ai-tools' in r['source_products'].split('|'))

    def test_lookup_and_rejection(self):
        response = json.loads(run_cli('--lookup', 'launchigniter').stdout)
        self.assertEqual(response['mode'], 'inspection')
        self.assertEqual(response['rows'][0]['review_lane'], 'EXCHANGE')
        for args in (('--limit', '0'), ('--product', 'made-up-category'), ('--lookup', 'nonexistent-id')):
            self.assertNotEqual(run_cli(*args).returncode, 0)

    def test_instructions_and_attribution(self):
        doc = ROOT / 'references/where-to-submit.md'
        self.assertIn('where-to-submit.md', (ROOT / 'workflows/authority-and-links.md').read_text())
        self.assertIn('where-to-submit.md', (ROOT / 'references/playbooks/authority/startup-backlink-directory-submissions.md').read_text())
        self.assertIn('Copyright (c) 2026 mmmmingos', (ROOT / 'references/where-to-submit-LICENSE.txt').read_text())
        for path in re.findall(r'\]\((?!https?://)([^)#]+)', doc.read_text()):
            self.assertTrue((doc.parent / path).is_file(), path)
        with (ROOT / 'assets/directory-discovery-sources.csv').open(newline='') as f:
            sources = [r for r in csv.DictReader(f) if r['source_url'] == META['repo']]
        self.assertEqual(len(sources), 1)
        self.assertEqual(sources[0]['verification_status'], 'DISCOVERY_SOURCE_ONLY')
        self.assertEqual(sources[0]['observed_candidate_count'], '1398')
