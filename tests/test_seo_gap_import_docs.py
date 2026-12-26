import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAYBOOKS = ROOT / "references" / "playbooks"

NEW_PLAYBOOKS = {
    PLAYBOOKS / "maintenance" / "ai-crawler-access-and-robots.md": "ai-crawler-access-and-robots.md",
    PLAYBOOKS / "maintenance" / "domain-migration.md": "domain-migration.md",
    PLAYBOOKS / "content" / "title-rewrites.md": "title-rewrites.md",
    PLAYBOOKS / "content" / "comparison-and-alternatives-pages.md": "comparison-and-alternatives-pages.md",
    PLAYBOOKS / "content" / "first-hand-proof-kb.md": "first-hand-proof-kb.md",
    PLAYBOOKS / "content" / "blog-refresh.md": "blog-refresh.md",
    PLAYBOOKS / "content" / "internal-link-routing.md": "internal-link-routing.md",
    PLAYBOOKS / "research" / "reddit-serp-mining.md": "reddit-serp-mining.md",
}

WORKFLOWS = {
    "site-audit.md": [
        "ai-crawler-access-and-robots.md",
        "domain-migration.md",
        "title-rewrites.md",
    ],
    "technical-seo-maintenance.md": [
        "ai-crawler-access-and-robots.md",
        "domain-migration.md",
    ],
    "content-production.md": [
        "internal-link-routing.md",
        "first-hand-proof-kb.md",
        "title-rewrites.md",
        "comparison-and-alternatives-pages.md",
        "blog-refresh.md",
    ],
    "research-and-ideation.md": ["reddit-serp-mining.md"],
    "authority-and-links.md": [
        "comparison-and-alternatives-pages.md",
        "reddit-serp-mining.md",
    ],
}


class IllyGapImportDocsTest(unittest.TestCase):
    def test_every_imported_playbook_exists_with_frontmatter(self):
        for path, _ in NEW_PLAYBOOKS.items():
            self.assertTrue(path.exists(), f"missing playbook: {path}")
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), f"missing frontmatter: {path}")
            for field in ("title:", "area:", "operational_addition:", "source_scope:"):
                self.assertIn(field, text.split("---", 2)[1])
            self.assertGreater(len(text), 1500, f"playbook too thin: {path}")

    def test_playbooks_are_wired_into_workflows(self):
        for workflow, names in WORKFLOWS.items():
            text = (ROOT / "workflows" / workflow).read_text(encoding="utf-8")
            for name in names:
                self.assertIn(name, text, f"{name} not wired into {workflow}")

    def test_skill_route_table_lists_new_jobs(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for phrase in (
            "ai-crawler-access-and-robots.md",
            "domain-migration.md",
            "title-rewrites.md",
            "comparison-and-alternatives-pages.md",
            "first-hand-proof-kb.md",
            "blog-refresh.md",
            "internal-link-routing.md",
            "reddit-serp-mining.md",
        ):
            self.assertIn(phrase, text)

    def test_destructive_and_external_actions_stay_gated(self):
        combined = "\n".join(
            path.read_text(encoding="utf-8").lower() for path in NEW_PLAYBOOKS
        )
        for phrase in (
            "explicit approval",
            "never",
            "do not",
        ):
            self.assertIn(phrase, combined)
        self.assertIn("requires the owner's explicit approval", combined)
        self.assertIn("never create, buy or borrow accounts", combined)
        self.assertIn("one hop", combined)

    def test_crawler_playbook_names_the_default_deny_trap(self):
        text = (PLAYBOOKS / "maintenance" / "ai-crawler-access-and-robots.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("default-deny", text)
        self.assertIn("Bingbot", text)
        self.assertIn("ChatGPT search", text)
        self.assertIn("robots.txt is advisory, not enforcement", text)

    def test_internal_link_playbook_keeps_the_position_test(self):
        text = (PLAYBOOKS / "content" / "internal-link-routing.md").read_text(encoding="utf-8")
        self.assertIn("40 percent", text)
        self.assertIn("contextual inbound", text)
        self.assertIn("internal-links-report.md", text)

    def test_internal_link_playbook_survives_the_field_test(self):
        """Regression guards for the seven fixes raised by the 2026-11-13 field test."""
        text = (PLAYBOOKS / "content" / "internal-link-routing.md").read_text(encoding="utf-8")
        for phrase in (
            "audit-only",
            "route map",
            "distinct canonical source urls",
            "narrative answer in `div`, `details` or `summary`",
            "0 observed",
            "not a proven orphan",
            "missing rows are not zeros",
            "offset basis",
            "local-only",
            "placement heuristic",
            "not additive",
        ):
            self.assertIn(phrase, text.lower(), f"missing field-test guard: {phrase}")
        self.assertIn("never write \"orphan\"", text.lower())

    def test_internal_link_playbook_survives_the_second_field_test(self):
        """Regression guards for the Declarix and HaulierScope field test, 2026-11-13."""
        text = (PLAYBOOKS / "content" / "internal-link-routing.md").read_text(encoding="utf-8").lower()
        for phrase in (
            "positive and negative fixtures",
            "directory and listing tables",
            "mapping coverage",
            "capture coverage",
            "search console coverage",
            "rate-limit",
            "indexability",
            "acquisition steps, downloads, app and auth paths",
            "route groups",
            "static over dynamic precedence",
            "canonical normalisation",
            "query-bearing request",
            "paragraph, section or whole body",
            "html-source",
            "raw-source and rendered-text positions separately",
            "proximity-only",
        ):
            self.assertIn(phrase, text, f"missing second field-test guard: {phrase}")

    def internal_link_text(self):
        return (PLAYBOOKS / "content" / "internal-link-routing.md").read_text(
            encoding="utf-8"
        ).lower()

    def test_internal_link_route_map_binds_sources_to_concrete_urls(self):
        text = self.internal_link_text()
        for phrase in (
            "/calculators/*", "/ai-landscape-generator", "flat calculator",
            "canonical_url, role, source_path, route_rule, route_params",
            "content/blog/posts/", "template source path", "concrete parameters",
            "source-unknown", "never invent a local filename",
        ):
            self.assertIn(phrase, text)

    def test_internal_link_classes_require_exclusion_evidence_not_only_tags(self):
        text = self.internal_link_text()
        for phrase in (
            "narrative, repeated template, related-module and cta-module",
            "source_url, target_url, container, class, reason, evidence_path",
            "count each classified occurrence once", "deduplicate qualifying source urls",
            "explain its reader reason instead of deciding from its tag alone",
        ):
            self.assertIn(phrase, text)

    def test_internal_link_low_source_threshold_does_not_define_orphanhood(self):
        text = self.internal_link_text()
        for phrase in (
            "zero internal inbound links of any kind", "`<3`", "review threshold",
            "**0 observed**", "**1–2 observed**", "neither label proves orphanhood",
            "not a search-engine requirement",
        ):
            self.assertIn(phrase, text)

    def test_internal_link_position_is_bound_to_the_new_occurrence(self):
        text = self.internal_link_text()
        for phrase in (
            "`draft_id`", "`target_url`, `anchor_text`, inserted span",
            "an earlier same-target link cannot satisfy a new draft",
            "defer an ambiguous duplicate", "occurrence_start, occurrence_end",
            "the mere presence of other valid links is not a failure",
            "its body/hash is stale",
        ):
            self.assertIn(phrase, text)

    def test_internal_link_position_basis_and_drift_are_unambiguous(self):
        text = self.internal_link_text()
        for phrase in (
            "normalise crlf and bare cr to lf", "closing delimiter and following newline",
            "preserve later body whitespace", "zero-based utf-16 code units",
            "opening `[`", "utf-16 length of that same prepared body",
            "not a rendered-page position", "reject an unclosed frontmatter",
            "defer a paragraph that does not match live context",
            "local-only, not live-verified", "not permission to publish",
        ):
            self.assertIn(phrase, text)

    def test_internal_link_metrics_do_not_diagnose_from_zero_clicks(self):
        text = self.internal_link_text()
        for phrase in (
            "source's final/partial data state", "disclose row limits",
            "zero clicks alone diagnose neither", "impressions show exposure, not traffic",
            "versioned rule", "reason per pair", "0 for unrelated (reject)",
            "must not silently rescale a saved audit", "not measured visitor flow",
        ):
            self.assertIn(phrase, text)
        self.assertNotIn("zero clicks is a content problem, not a link problem", text)
        self.assertNotIn("no waiting on a search engine", text)
        self.assertIn("not search-engine crawling, indexing, ranking outcomes", text)

    def test_internal_link_audit_only_requires_unchanged_source_and_prepared_text(self):
        text = self.internal_link_text()
        for phrase in (
            "prepared copies under the report directory", "never by editing the source tree",
            "before/after source inventory", "byte sha-256 hashes",
            "source bytes must be unchanged", "list evidence paths separately",
            "existing editorial review and owner approval of the specific drafts",
            "a merge of this playbook does not approve any site draft",
            "a later annotation is a new version", "no forced hubs",
            "**optional context.**", "at most one contextual return link",
            "when it helps the reader",
            "never require a reciprocal link or treat this cap as a quota",
        ):
            self.assertIn(phrase, text)
        self.assertNotIn("**symmetry.**", text)


class RobotsCheckerTest(unittest.TestCase):
    def setUp(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import robots_ai_crawler_check as checker  # noqa: PLC0415

        self.checker = checker

    def test_default_deny_with_googlebot_only_allow_blocks_search_crawlers(self):
        body = "\n".join(
            [
                "User-agent: *",
                "Disallow: /",
                "",
                "User-agent: Googlebot",
                "Allow: /",
            ]
        )
        groups = self.checker.parse_groups(body)
        self.assertTrue(self.checker.default_deny(groups))
        verdict = self.checker.verdict_for(groups, "Bingbot")
        self.assertEqual(verdict["verdict"], "blocked")
        google = self.checker.verdict_for(groups, "Googlebot")
        self.assertEqual(google["verdict"], "allowed")

    def test_explicit_allow_group_keeps_crawler_open(self):
        body = "\n".join(
            [
                "User-agent: *",
                "Disallow: /admin",
                "",
                "User-agent: OAI-SearchBot",
                "Allow: /",
            ]
        )
        groups = self.checker.parse_groups(body)
        self.assertFalse(self.checker.default_deny(groups))
        self.assertEqual(self.checker.verdict_for(groups, "OAI-SearchBot")["verdict"], "allowed")
        self.assertEqual(self.checker.verdict_for(groups, "Bingbot")["verdict"], "allowed")

    def test_sitemap_lines_are_collected(self):
        body = "Sitemap: https://example.com/sitemap.xml\nUser-agent: *\nAllow: /"
        self.assertEqual(
            self.checker.sitemaps(body), ["https://example.com/sitemap.xml"]
        )

    def test_host_normalisation(self):
        self.assertEqual(
            self.checker.normalise("https://Example.com/"), "Example.com"
        )


class RedirectMapTest(unittest.TestCase):
    def setUp(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import verify_redirect_map as verifier  # noqa: PLC0415

        self.verifier = verifier
        self.row = verifier.Row(old_path="/old", new_path="/new")

    def test_csv_reader_requires_both_columns(self):
        import tempfile

        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as handle:
            handle.write("old_path,new_path\n/a,/b\n/c,/d\n")
            path = handle.name
        rows = self.verifier.read_map(path)
        self.assertEqual([r.old_path for r in rows], ["/a", "/c"])

    def test_single_hop_passes(self):
        result = self.verifier.evaluate(self.row, "https://x.test", (301, "/new"), (200, ""))
        self.assertEqual(result["verdict"], "PASS")

    def test_chain_fails(self):
        result = self.verifier.evaluate(self.row, "https://x.test", (301, "/new"), (302, "/newer"))
        self.assertEqual(result["verdict"], "FAIL")
        self.assertIn("chain", result["reason"])

    def test_dead_old_url_fails(self):
        result = self.verifier.evaluate(self.row, "https://x.test", (404, ""), None)
        self.assertEqual(result["verdict"], "FAIL")

    def test_wrong_target_fails(self):
        result = self.verifier.evaluate(self.row, "https://x.test", (301, "/elsewhere"), (200, ""))
        self.assertEqual(result["verdict"], "FAIL")

    def test_direct_200_fails(self):
        result = self.verifier.evaluate(self.row, "https://x.test", (200, ""), None)
        self.assertEqual(result["verdict"], "FAIL")


if __name__ == "__main__":
    unittest.main()
