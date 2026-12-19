import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "references/playbooks/content/programmatic-seo.md"


def gate():
    return GUIDE.read_text().split("## One-template launch and weekly review\n")[1].split("## Evidence-safe AI-search guidance")[0]


def test_cohort_gate_links_resolve():
    assert "programmatic-seo.md#one-template-launch-and-weekly-review" in (ROOT / "workflows/content-production.md").read_text()
    for link in re.findall(r"\]\((\.\./[^)]+)\)", gate()):
        path, _, anchor = link.partition("#")
        targets = re.findall(r"^#+ (.+)$", (GUIDE.parent / path).read_text(), re.M)
        assert anchor in {h.lower().replace(" ", "-").replace(",", "") for h in targets}


def test_gate_distinguishes_url_states_and_reports_a_real_denominator():
    for value in ("indexable candidate", "available to users / noindex", "not generated", "duplicate / fold into canonical", "intended, reachable, eligible and observed indexed URLs separately"):
        assert value in gate()


def test_gate_does_not_authorize_publication_or_spend():
    for value in ("£0 in new spend", "Do not start a new job", "Submit only under exact approval", "hold when evidence is missing", "does not prove overload"):
        assert value in gate()
