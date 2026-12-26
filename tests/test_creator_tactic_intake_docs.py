import csv
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CreatorTacticIntakeDocsTests(unittest.TestCase):
    def test_mechanic_first_playbook_requires_a_bounded_learning_loop(self):
        text = (
            ROOT
            / "references"
            / "playbooks"
            / "foundations"
            / "mechanic-first-growth-experiments.md"
        ).read_text(encoding="utf-8")
        for phrase in (
            "Define the behavior before the build",
            "Transfer mechanisms, not surfaces",
            "Run the smallest reversible test",
            "Pre-register the decision",
            "Views, likes, bookmarks, rankings, links",
            "REJECTED_OR_PROHIBITED",
            "Manufactured consensus",
            "three-way exchanges designed to conceal coordination",
            "residential-proxy account setups intended to misrepresent geography",
            "https://x.com/jammer3k/status/2088618901902901633",
            "not an SEO experiment",
            "adopt | revise | reject | inconclusive",
        ):
            self.assertIn(phrase, text)

    def test_topic_architecture_rejects_depth_inflation_and_has_templates(self):
        text = (
            ROOT
            / "references"
            / "playbooks"
            / "content"
            / "topic-architecture-and-internal-link-ledger.md"
        ).read_text(encoding="utf-8")
        for phrase in (
            "self-reported observational findings",
            "not independently replicated causal proof",
            "universal “topical authority score,”",
            "No thin support pages",
            "Navigation and footer links",
            "Every planned link gets one row",
        ):
            self.assertIn(phrase, text)

        with (ROOT / "assets" / "topic-architecture-map.csv").open(
            newline="", encoding="utf-8"
        ) as handle:
            topic_fields = set(csv.DictReader(handle).fieldnames or [])
        with (ROOT / "assets" / "internal-link-ledger.csv").open(
            newline="", encoding="utf-8"
        ) as handle:
            link_fields = set(csv.DictReader(handle).fieldnames or [])

        self.assertTrue(
            {"page_role", "distinct_value", "evidence_required", "money_page_url"}.issubset(
                topic_fields
            )
        )
        self.assertTrue(
            {"source_url", "destination_url", "anchor_text", "reader_reason"}.issubset(
                link_fields
            )
        )

    def test_openpr_claims_are_corrected_and_not_generalized(self):
        text = (
            ROOT
            / "references"
            / "playbooks"
            / "authority"
            / "press-release-distribution.md"
        ).read_text(encoding="utf-8")
        for phrase in (
            "**one free press release per 30 days**",
            "**no more than five in-text backlinks**",
            "own pages were inconsistent",
            "do **not** go live immediately",
            "15 fresh public releases",
            "does not prove that an allowed backlink becomes clickable",
            "No ranking or indexing promises",
            "optimized-anchor links in press releases",
            "External writes need approval",
            "Sequence is not causation",
        ):
            self.assertIn(phrase, text)

        with (ROOT / "assets" / "press-release-distribution-registry.csv").open(
            newline="", encoding="utf-8"
        ) as handle:
            rows = list(csv.DictReader(handle))
        self.assertGreaterEqual(len(rows), 1)
        row = next(row for row in rows if row["platform"] == "openPR")
        self.assertEqual(row["platform"], "openPR")
        self.assertEqual(row["verification_status"], "VERIFIED_CANDIDATE")
        self.assertIn("up to five followed links", row["source_claims_unverified"])
        self.assertIn("no more than five in-text backlinks", row["official_observations"])
        self.assertIn("another destination-owned page said three links", row["official_observations"])
        self.assertEqual(
            row["sample_link_attribute_observed"],
            "no_publisher_destination_hyperlink_observed_in_15_fresh_samples",
        )
        self.assertIn("No claim of guaranteed indexation", row["notes"])

    def test_local_press_release_claim_is_split_from_value_path(self):
        playbook = (
            ROOT
            / "references"
            / "playbooks"
            / "authority"
            / "press-release-distribution.md"
        ).read_text(encoding="utf-8")
        registry_path = ROOT / "assets" / "press-release-distribution-registry.csv"
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        workflow = (ROOT / "workflows" / "authority-and-links.md").read_text(
            encoding="utf-8"
        )

        for phrase in (
            "https://x.com/onelegchris/status/2089059633734262801",
            "300 syndicated copies are not 300 independent editorial endorsements",
            "Google Business Profile map",
            "PR Underground Basic at $74.99",
            "EIN Presswire Basic at $149",
            "Do not start with a subscription",
        ):
            self.assertIn(phrase, playbook)
        self.assertIn("actual job: zero-cost rehearsal", skill)
        self.assertIn("First classify the actual job", workflow)
        self.assertIn("IssueWire` stays `VERIFY_AT_CHECKOUT", workflow)

        with registry_path.open(newline="", encoding="utf-8") as handle:
            rows = {row["platform"]: row for row in csv.DictReader(handle)}
        self.assertEqual(len(rows), 7)
        self.assertEqual(rows["IssueWire"]["verification_status"], "VERIFY_AT_CHECKOUT")
        self.assertEqual(rows["PR Underground Basic"]["verification_status"], "VALUE_CANDIDATE")
        self.assertEqual(rows["EIN Presswire Basic"]["verification_status"], "VALUE_CANDIDATE_GMB")
        self.assertIn("$74.99", rows["PR Underground Basic"]["official_observations"])
        self.assertIn("Google My Business", rows["EIN Presswire Basic"]["official_observations"])

    def test_new_playbooks_are_routed_and_guarded(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        research = (ROOT / "workflows" / "research-and-ideation.md").read_text(
            encoding="utf-8"
        )
        content = (ROOT / "workflows" / "content-production.md").read_text(
            encoding="utf-8"
        )
        authority = (ROOT / "workflows" / "authority-and-links.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("mechanic-first-growth-experiments.md", research)
        self.assertIn("topic-architecture-and-internal-link-ledger.md", research)
        self.assertIn("topic-architecture-and-internal-link-ledger.md", content)
        self.assertIn("press-release-distribution.md", authority)
        self.assertIn("minute-level indexing", skill)
        self.assertIn("not a topical-authority score", skill)


if __name__ == "__main__":
    unittest.main()
