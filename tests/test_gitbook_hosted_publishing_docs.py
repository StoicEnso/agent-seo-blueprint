import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AUTHORITY = ROOT / "references/playbooks/authority"
HEADING = "GitBook: public documentation, not a directory"


def gitbook_section():
    return (AUTHORITY / "hosted-publishing-experiments.md").read_text().split(f"## {HEADING}\n")[1].split("\n## ")[0]


def test_directory_routes_gitbook_without_registering_it():
    guide = (AUTHORITY / "directory-submissions.md").read_text()
    assert "(hosted-publishing-experiments.md#gitbook-public-documentation-not-a-directory)" in guide
    for name in ("startup-backlink-candidates", "directory-submission-tracker"):
        with (ROOT / f"assets/{name}.csv").open(newline="") as asset:
            assert all("gitbook" not in row[0].lower() for row in csv.reader(asset) if row)
    assert (ROOT / "assets/hosted-publishing-experiment.csv").is_file()


def test_publication_requires_exact_scope_and_does_not_require_paid_services():
    section = gitbook_section()
    for value in ("Draft offline first", "£0 in new spend", "separately approved for that scope", "**If approved, use GitBook directly.**", "**Preview**", "expose other drafts", "No SomePoster, forced indexer, or bulk posting"):
        assert value in section


def test_publishing_crawl_eligibility_link_and_outcome_stay_distinct():
    section = gitbook_section()
    for value in ("publish-to-index timeline", "None of those claims is verified", "without signing in", "`href`", "`rel`", "`X-Robots-Tag`", "not ranking credit", "observed indexation", "qualified outcomes"):
        assert value in section
