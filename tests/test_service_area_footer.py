import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / 'references/playbooks/maintenance/local-business-profile-audit.md'
TEXT = GUIDE.read_text(encoding='utf-8').split('#### Service-area footers and location pages', 1)[1].split('### 8.', 1)[0]


class ServiceAreaCheck(unittest.TestCase):
    def test_audit_entry_point(self):
        workflow = (ROOT / 'workflows/site-audit.md').read_text(encoding='utf-8')
        self.assertIn('local-business-profile-audit.md#service-area-footers-and-location-pages', workflow)

    def test_policy_not_a_blanket_ban(self):
        for item in ('spam-policies#keyword-stuffing', 'spam-policies#doorway-abuse',
                     'does not ban service areas', 'did not name footers', 'no safe city-count'):
            self.assertIn(item, TEXT)

    def test_evidence_and_change_control(self):
        for item in ('needs verification', 'No automatic deletion', 'Get approval for the exact change',
                     'matched Search Console periods', 'Timing alone'):
            self.assertIn(item, TEXT)
