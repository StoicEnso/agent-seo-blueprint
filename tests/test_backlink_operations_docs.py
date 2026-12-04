import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BACKLINK = ROOT / "references/backlink-operations.md"
CADENCE = ROOT / "references/search-review-cadence.md"
TRACKER = ROOT / "assets/backlink-operations-tracker.md"


def contents(path):
    return path.read_text(encoding="utf-8")


def anchor(heading):
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")


class BacklinkOperationsDocs(unittest.TestCase):
    def test_existing_entry_points_route_to_new_references(self):
        skill = contents(ROOT / "SKILL.md")
        self.assertIn("workflows/authority-and-links.md", skill)
        self.assertIn("workflows/monitoring.md", skill)
        routes = {
            "authority-and-links.md": ("backlink-operations.md",),
            "monitoring.md": ("backlink-operations.md", "search-review-cadence.md"),
            "site-audit.md": ("search-review-cadence.md",),
            "technical-seo-maintenance.md": ("search-review-cadence.md",),
        }
        if (ROOT / "workflows/recurring-work-delivery.md").is_file():
            routes["recurring-work-delivery.md"] = ("backlink-operations.md",)
        for path, refs in routes.items():
            for ref in refs:
                self.assertIn(f"../references/{ref}", contents(ROOT / "workflows" / path))

    def test_added_relative_links_and_anchors_resolve(self):
        workflow_files = list((ROOT / "workflows").glob("*.md"))
        for src in [BACKLINK, CADENCE, TRACKER, *workflow_files]:
            for link in re.findall(r"\]\(([^ )]+)\)", contents(src)):
                if "//" in link or not link or link.startswith("mailto:"):
                    continue
                if src in workflow_files and not any(x.name in link for x in (BACKLINK, CADENCE, TRACKER)):
                    continue
                path, _, fragment = link.partition("#")
                destination = (src.parent / path).resolve() if path else src
                with self.subTest(source=src.name, link=link):
                    self.assertTrue(destination.is_file())
                    if fragment:
                        headings = re.findall(r"^#+ (.*)$", contents(destination), re.M)
                        self.assertIn(fragment, {anchor(h) for h in headings})

    def test_all_seven_tactics_and_thirteen_revid_ideas_have_decisions(self):
        text = contents(BACKLINK)
        natia = text.split("## 5.", 1)[1].split("## 6.", 1)[0]
        revid = text.split("## 6.", 1)[1].split("## 7.", 1)[0]
        self.assertEqual(re.findall(r"^\| \*\*(\d+)\.", natia, re.M), [str(i) for i in range(1, 8)])
        labels = re.findall(r"^\| \*\*(.*?)\*\* \|", revid, re.M)
        self.assertEqual(re.findall(r"\b\d+\b", " ".join(labels)), [str(i) for i in range(1, 14)])
        for phrase in ("2128241737789223368", "2128113094702370816", "£0 in new spend", "No schedulable send or submission", "exact rendered `href`", "unavailable"):
            self.assertIn(phrase, text)
        for label in ("actual sends", "unlinked mentions", "editorial links", "actual spend", "stop rule"):
            self.assertIn(label, contents(TRACKER).lower())

    def test_natia_source_map_accounts_for_each_slide_and_preserves_review_gates(self):
        section = contents(BACKLINK).split("## 9. Natia source map", 1)[1]
        order = re.findall(r"^\| \[(0[1-9])\]\(https://pbs\.twimg\.com/media/", section, re.M)
        self.assertEqual(order, [f"{n:02}" for n in range(1, 10)])
        for phrase in ("£0 in new spend", "Do not enforce DR 30+", "Do not bulk-import",
                       "No minimum prospect", "not an earned editorial backlink", "Do not send these examples"):
            self.assertIn(phrase, section)
        self.assertIn("#9-natia-source-map-all-nine-slides", contents(TRACKER))

    def test_guest_article_collaboration_requires_editorial_independence(self):
        section = contents(BACKLINK).split("## Guest articles and editorial collaborations", 1)[1].split("## 6.", 1)[0]
        for phrase in ('contributor guidelines', 'Unknown cost is not free', 'neither publication nor links', 'followed-link quid pro quo', 'rel="sponsored"', 'original thread privately', 'nothing here authorises a send'):
            self.assertIn(phrase, section)

    def test_article_refresh_gates_and_routes(self):
        doc = ROOT / "references/article-refresh-dates.md"
        text = contents(doc)
        for phrase in ("2128344358516892057", "`article-refresh`", "`dateModified`", "`datePublished` intact", "<time datetime=", "no receipt", "28 and, where useful, 56", "observational", "No external announcement"):
            self.assertIn(phrase, text)
        self.assertIn("(article-refresh-dates.md)", contents(CADENCE))
        self.assertIn("(../references/article-refresh-dates.md)", contents(ROOT / "workflows/content-production.md"))

    def test_search_deltas_keep_evidence_and_schedule_boundaries(self):
        text = contents(CADENCE).lower()
        for phrase in ("first review", "daily:", "weekly:", "monthly:", "fixed comparison cohort", "inspection source", "one next action", "first comparable 28-day result", "more than four clicks", "depth unknown", "only when visible for the same property and window", "no new routine or url submission", "for this google workflow", "do **not** copy or run"):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
