"""Run with uv run --with tldextract==5.4.0 python -m unittest tests.test_buyer_citations."""

import csv
import tempfile
import unittest
from pathlib import Path

from scripts.buyer_citations import main


class BuyerCitations(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.url = "https://blog.review.co.uk/mail"
        self.runs = [
            dict(run=f"r{i}", id="q1", engine="shop", replicate=i, status="captured",
                 question="Which inbox should we choose?", type="best", mode="search",
                 picked="0", recommendations="Acme | Acme | Mail Standard")
            for i in [1, 2, 3]
        ]
        self.citations = [dict(run="r1", url=self.url), dict(run="r2", url=self.url)]
        self.args = ["--owned", "inbox.co.uk", "--run", "2026-02-10-0930"]

    def save(self, name, rows):
        f = self.root / name
        with f.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        return str(f)

    def run_panel(self, *extra, out="results"):
        return main([*self.args, "--ledger", self.save("runs.csv", self.runs),
                     "--citations", self.save("urls.csv", self.citations), "--out", str(self.root / out), *extra])

    def results(self, name, out="results"):
        with next((self.root / out).glob("*-" + name + ".csv")).open(encoding="utf-8-sig") as f:
            return list(csv.DictReader(f))

    def prior(self):
        return ["--prior-ledger", self.save("old.csv", self.runs),
                "--prior-citations", self.save("old-urls.csv", self.citations)]

    def test_distinct_answers_and_private_suffixes(self):
        self.citations.extend([self.citations[0], dict(run="r1", url="https://review.co.uk/test"),
                               dict(run="r1", url="https://good.github.io/"),
                               dict(run="r1", url="https://better.github.io/")])
        summary = self.run_panel()
        self.assertEqual((summary["domains"], summary["pages"]), (3, 4))
        first = self.results("domains")[0]
        self.assertEqual(first["domain"], "review.co.uk")
        self.assertEqual(first["cited_shop"], "2")
        self.assertEqual((first["other_picks"], first["repeated_pairs"]), ("2", "1"))
        self.assertEqual(first["products"], '{"Acme": 2, "Mail Standard": 2}')
        self.assertEqual(first["example_review"], "verify coverage")
        self.assertEqual(summary["discovery"]["named"]["observed"], 0)
        with self.assertRaises(FileExistsError):
            self.run_panel()

    def test_missing_branded_unscored_and_restricted(self):
        self.runs[2]["status"] = "quota"
        self.runs.extend([dict(self.runs[0], id="b", run="b", type="branded", picked=""),
                          dict(self.runs[0], id="q2", run="z", recommendations="")])
        self.citations.append(dict(run="b", url=self.url))
        summary = self.run_panel("--restricted", "q1")
        self.assertEqual(summary["missing"], 1)
        self.assertEqual(summary["discovery"]["picked"], dict(yes=0, observed=3))
        self.assertEqual(summary["branded"]["picked"]["observed"], 0)
        self.assertEqual((summary["other_picks"], summary["open_choices"]), (2, 0))
        self.assertEqual(self.results("pages")[0]["review"], "diagnostic only")

    def test_comparison_requires_complete_matching_triples(self):
        prior = self.prior()
        for row in self.runs:
            row.update(picked="1", recommendations="Inbox")
        self.citations = [dict(run="r1", url="https://inbox.co.uk/")]
        self.assertEqual(self.run_panel(*prior)["changes"], {"repeated gain": 1})
        diff = self.results("comparisons")[0]
        self.assertEqual((diff["added"], diff["lost"]), ("inbox.co.uk", "review.co.uk"))
        self.assertEqual(self.results("pages")[0]["review"], "own page")
        self.assertEqual(self.results("pages")[0]["cited_shop"], "1")
        self.assertEqual(self.results("pages")[0]["other_shop"], "0")
        self.runs[2]["picked"] = "0"
        self.assertEqual(self.run_panel(*prior, out="partial")["changes"], {"mixed": 1})
        self.runs[2]["mode"] = "another model"
        self.assertEqual(self.run_panel(*prior, out="mismatch")["changes"], {"unmatched": 1})
        self.runs.pop()
        self.assertEqual(self.run_panel(*prior, out="incomplete")["changes"], {"unmatched": 1})

    def test_separate_updates_and_competitors(self):
        self.citations.append(dict(run="r1", url="https://inbox.com/more"))
        sources = self.save("review.csv", [dict(url=self.url, kind="Article", brand_in_text="yes",
                                                http_or_error="200")])
        self.run_panel("--sources", sources, "--rival", "inbox.com")
        self.assertEqual([r["review"] for r in self.results("pages")], ["check accuracy", "provider research"])

    def test_reject_unmatched_or_prompted_and_unsafe_links(self):
        for bad in [dict(run="unknown", url=self.url), dict(run="r1", url="https://a:b@example.com"),
                    dict(run="r2", url="javascript:alert(1)"), dict(run="r1", url="https://x.com/?token=y"),
                    dict(run="r1", url=self.url, turn=2)]:
            self.citations = [bad]
            with self.assertRaises(ValueError):
                self.run_panel()
        self.citations = [dict(run="r1", url=self.url)]
        self.runs[0]["type"] = "challenge"
        with self.assertRaises(ValueError):
            self.run_panel()

    def test_malicious_text_is_inert(self):
        for row in self.runs:
            row["question"] = "=<script>alert(1)</script>"
        self.run_panel()
        self.assertTrue(self.results("questions")[0]["question"].startswith("'="))
        report = next((self.root / "results").glob("*.html")).read_text()
        self.assertNotIn("<script>alert", report)
        self.assertIn("&lt;script&gt;", report)


    def test_mode_conflict_and_nonfirst_turn_variants(self):
        proof = self.save("proof.csv", [dict(run="r1", mode="private")])
        with self.assertRaisesRegex(ValueError, "Conflicting mode"):
            self.run_panel("--provenance", proof)
        for kind in ("follow up", "Follow-Up", "challenge", "second_turn"):
            self.runs[0]["type"] = kind
            with self.assertRaisesRegex(ValueError, "prompted turns"):
                self.run_panel()

    def test_review_evidence_and_owned_misses_with_no_pick(self):
        self.citations.append(dict(run="r3", url="https://inbox.co.uk/test"))
        self.runs[-1]["recommendations"] = "||"
        self.runs.append(dict(self.runs[0], run="b", id="b", type="Branded"))
        entry = dict(url=self.url, kind="Article", brand_in_text="yes", http_or_error="200",
                     coverage="covered_wrong_facts", proof_ref="", checked_at="2026-02-01")
        with self.assertRaisesRegex(ValueError, "dated evidence"):
            self.run_panel("--sources", self.save("audit.csv", [entry]))
        entry["proof_ref"] = "evidence/page.md"
        report = self.run_panel("--sources", self.save("audit.csv", [entry]))
        self.assertEqual(report["branded"]["answers"], 1)
        self.assertEqual(report["other_picks"], 2)
        correction, owned = self.results("pages")
        self.assertIn("correction", correction["review"])
        self.assertEqual(owned["owned_cited_not_picked"], "1")
        self.assertEqual(owned["other_picks"], "0")

    def test_never_export_local_hosts_or_keys(self):
        for url in ["https://127.0.0.1/test", "http://localhost/test", "https://[::1]/",
                    "https://test.local/a", "https://test.com/?api_key=EXAMPLE"]:
            self.citations = [dict(run="r1", url=url)]
            with self.assertRaises(ValueError):
                self.run_panel()

    def test_role_gaps_require_observed_citations_and_known_rivals(self):
        for row in self.runs:
            row["linked"] = "0"
        target = self.save("targets.csv", [dict(id="q1", path="/plans", buyer="support team")])
        self.run_panel("--targets", target, "--rival", "review.co.uk")
        q = self.results("questions")[0]
        self.assertEqual((q["zero_primary"], q["role_review"]), ("shop", "verify role coverage"))
        self.runs[2]["linked"] = ""
        self.run_panel("--targets", target, "--rival", "review.co.uk", out="unknown")
        q = self.results("questions", out="unknown")[0]
        self.assertEqual((q["zero_primary"], q["unknown_primary"], q["role_review"]), ("", "shop", ""))
