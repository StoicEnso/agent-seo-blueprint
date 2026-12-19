import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLAYBOOK = (ROOT / 'references/playbooks/authority/directory-submissions.md').read_text()


def test_founder_page_has_mixed_link_evidence_and_no_submission_authority():
    founder = PLAYBOOK.split('### Founder.page —', 1)[1].split('### Fandom —', 1)[0]
    for value in (
        'https://founder.page/start',
        'https://founder.page/d4m1n',
        'https://founder.page/nocodeworks',
        'rel="noopener nofollow"',
        'rel="noopener"',
        'exact approval',
        'No indexing request is included',
    ):
        assert value in founder


def test_fandom_history_is_preserved_but_not_queued_as_a_submission():
    with (ROOT / 'assets/startup-backlink-candidates.csv').open(newline='') as handle:
        rows = [row for row in csv.DictReader(handle) if row['candidate_name'] == 'Fandom']
    assert len(rows) == 1
    assert rows[0]['source_url'] == 'https://x.com/hridoyreh/status/2079831605863178416'
    assert rows[0]['submission_url'] == ''
    assert 'EXCLUDE from backlink submission and opportunity queues' in rows[0]['notes']
    assert 'https://community.fandom.com/wiki/Fandom_Community_Guidelines' in PLAYBOOK
    assert 'https://x.com/hridoyreh/status/2128859369995420015' in PLAYBOOK
    with (ROOT / 'assets/directory-submission-tracker.csv').open(newline='') as handle:
        assert all('fandom' not in row['destination'].casefold() for row in csv.DictReader(handle))
