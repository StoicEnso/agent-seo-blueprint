import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs/seo-maintenance-prd.md"
CHECKLIST = re.compile(r"## Weekly operator checklist\n(.*?)\n## Requirements", re.S)
ROUTE = "../docs/seo-maintenance-prd.md#weekly-operator-checklist"


def checklist():
    return CHECKLIST.search(GUIDE.read_text(encoding="utf-8"))[1]


def test_existing_workflows_route_to_weekly_checklist():
    assert ROUTE in (ROOT / "workflows/monitoring.md").read_text(encoding="utf-8")
    recurring = ROOT / "workflows/recurring-work-delivery.md"
    if recurring.exists():
        assert ROUTE in recurring.read_text(encoding="utf-8")
    for link in re.findall(r"\]\((\.\./[^)]+)\)", checklist()):
        path, _, anchor = link.partition("#")
        target = GUIDE.parent / path
        assert target.is_file(), link
        if anchor:
            headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
            slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
            assert anchor in slugs, link


def test_gsc_filter_examples():
    long_query, comparison = (
        re.compile(pattern)
        for pattern in re.findall(r": `([^`]+)`", checklist().split("Optional GSC filters.")[1])
    )
    assert not long_query.fullmatch("one two three four five six seven")
    assert long_query.fullmatch("one two three four five six seven eight")
    assert long_query.fullmatch("one two three four five six seven eight nine")
    assert comparison.search("Product A VS Product B")
    assert comparison.search("how to switch from Product A")
    assert not comparison.search("purchase invoices")
    assert comparison.search("is swimming better than running")  # intent still needs review


def test_source_mapping_retains_all_30_points():
    mapping = GUIDE.read_text(encoding="utf-8").split("## Source-to-work map")[1].split("## Pilot acceptance")[0]
    assert [int(n) for n in re.findall(r"^\| (\d+) \|", mapping, re.M)] == list(range(1, 31))
    assert "x.com" not in checklist()
