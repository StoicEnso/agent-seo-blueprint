import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / 'references/playbooks/maintenance/aeo-baseline.md'
SHEET = ROOT / 'assets/aeo-baseline.csv'


class BaselineTest(unittest.TestCase):
    def test_blank_template_matches_checks(self):
        with SHEET.open(encoding='utf-8', newline='') as stream:
            rows = list(csv.DictReader(stream))
        ids = re.findall(r'^(\d+)\. \*\*', GUIDE.read_text(), re.M)
        self.assertEqual(ids, list('12345678'))
        self.assertEqual([r['check_id'] for r in rows], ids)
        for row in rows:
            self.assertNotIn(None, row)
            self.assertNotIn(None, row.values())
            self.assertEqual(row['status'], 'not_checked')
            for field in ('value', 'evidence_ref', 'property_or_profile'):
                self.assertEqual(row[field], '')

    def test_workflow_links_resolve(self):
        for name in ('workflows/monitoring.md', 'workflows/geo-audit.md'):
            path = ROOT / name
            targets = {(path.parent / ref).resolve() for ref in
                       re.findall(r'\]\(([^)]+aeo-baseline\.(?:md|csv))\)', path.read_text())}
            self.assertEqual(targets, {GUIDE, SHEET})
        for ref in re.findall(r'\]\(([^)]+)\)', GUIDE.read_text()):
            if not ref.startswith('https://'):
                self.assertTrue((GUIDE.parent / ref).is_file(), ref)
