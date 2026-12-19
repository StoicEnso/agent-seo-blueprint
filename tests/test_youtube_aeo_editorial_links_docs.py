from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
PLAYBOOK = "references/playbooks/content/youtube-aeo-and-editorial-links.md"


class YouTubeAeoEditorialLinksDocsTests(unittest.TestCase):
    def test_playbook_is_routed_from_skill_and_all_three_workflows(self):
        self.assertIn(f"`{PLAYBOOK}`", (ROOT / "SKILL.md").read_text())
        for workflow in ("content-production", "geo-audit", "authority-and-links"):
            with self.subTest(workflow=workflow):
                file = ROOT / "workflows" / f"{workflow}.md"
                link = "../" + PLAYBOOK
                self.assertIn(f"({link})", file.read_text())
                self.assertTrue((file.parent / link).is_file())

    def test_one_pilot_distinguishes_outcomes_and_requires_approval(self):
        text = (ROOT / PLAYBOOK).read_text()
        for fact in (
            "one query, one video, one relevant owned destination",
            "zero incremental spend",
            "No artificial views",
            "explicit approval",
            "Answer visibility",
            "Owned YouTube link and referrals",
            "Earned editorial backlink",
            "not an earned editorial backlink",
        ):
            with self.subTest(fact=fact):
                self.assertIn(fact, text)
