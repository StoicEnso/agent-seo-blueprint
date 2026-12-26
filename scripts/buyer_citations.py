# /// script
# requires-python = ">=3.10"
# dependencies = ["tldextract==5.4.0"]
# ///
"""Build a review queue from redacted, human-scored buyer answers. No live requests."""

import argparse
import csv
import hashlib
import html
import ipaddress
import json
import re
from collections import Counter, defaultdict
from datetime import datetime
from functools import cache
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit


# Use the packaged suffix snapshot. Separate tenants on shared hosting.
@cache
def extractor():
    import tldextract
    return tldextract.TLDExtract(suffix_list_urls=(), cache_dir=None, include_psl_private_domains=True)


def domain(url):
    parts = urlsplit(url)
    sensitive = {"key", "token", "api_key", "apikey", "access_token", "auth", "signature",
                 "email", "password", "session", "session_id", "secret", "x-amz-signature"}
    if (parts.scheme not in {"http", "https"} or not parts.hostname or "@" in parts.netloc
            or re.search(r"[\s\\]", url)
            or any(k.lower() in sensitive for k, _ in parse_qsl(parts.query, keep_blank_values=True))):
        raise ValueError("Provide public, redacted HTTP(S) URLs only")
    host = parts.hostname.rstrip(".").encode("idna").decode("ascii")
    try:
        addr = ipaddress.ip_address(host)
    except ValueError:
        if (not re.fullmatch(r"[a-z0-9.-]+\.[a-z][a-z0-9-]*", host)
                or host.endswith((".local", ".internal", ".localhost", ".lan"))):
            raise ValueError("Expected a public hostname")
    else:
        if not addr.is_global:
            raise ValueError("Private address in citation")
    return extractor()(host).top_domain_under_public_suffix or host


def read(path, required):
    if path is None:
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = set(required.split()) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path.name}: missing columns {sorted(missing)}")
        rows = list(reader)
    if any(None in r or None in r.values() for r in rows):
        raise ValueError(f"{path.name}: malformed rows")
    return rows


def index(rows, column):
    out = {}
    for row in rows:
        key = row[column]
        if not key.strip() or key in out:
            raise ValueError(f"Blank or duplicate {column}")
        out[key] = row
    return out


def write_csv(path, fields, rows):
    def cell(value):
        if isinstance(value, str) and re.match(r"^\s*[=+@-]", value):
            return "'" + value
        return value

    with path.open("x", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(fields)
        for row in rows:
            writer.writerow([cell(row[k]) for k in fields])


def counts(rows):
    result = {"answers": len(rows)}
    for key in ("named", "linked", "picked", "first"):
        scores = [int(r[key]) for r in rows if r.get(key) in ("0", "1")]
        result[key] = {"yes": sum(scores), "observed": len(scores)}
    return result


def is_other(row):
    return row["picked"] == "0" and any(x.strip() for x in row["recommendations"].split("|"))


class Panel:
    def __init__(self, ledger, citations, provenance, forced):
        all_rows = read(ledger, "run engine id replicate type question status picked recommendations")
        if not all_rows:
            raise ValueError("Empty answer panel")
        self.slots = index(all_rows, "run")
        self.proof = index(read(provenance, "run mode"), "run")
        self.engines = sorted({r["engine"] for r in all_rows})
        self.questions = {}
        self.groups = defaultdict(dict)
        self.answers = {}
        self.urls = defaultdict(set)
        self.domains = defaultdict(set)
        self.sources = defaultdict(set)
        self.forced = set(forced)
        for k, r in self.slots.items():
            r["type"] = r["type"].strip().casefold()
            label = re.sub(r"[\W_]", "", r["type"])
            if (r.get("turn", "1") != "1" or label.startswith(("challenge", "followup", "prompted", "secondturn"))):
                raise ValueError("Keep prompted turns in a separate file")
            recorded_mode = self.proof.get(k, {}).get("mode", "").strip()
            if recorded_mode and r.get("mode", "").strip() and recorded_mode != r["mode"].strip():
                raise ValueError("Conflicting mode evidence")
            q, engine = r["id"], r["engine"]
            spec = (r["type"], r["question"], r.get("version", ""))
            if not all(s.strip() for s in [q, engine, *spec[:2], r["status"]]):
                raise ValueError("Blank question, type, engine or status")
            if self.questions.setdefault(q, spec) != spec:
                raise ValueError("Inconsistent wording, version or type within one question")
            rep = int(r["replicate"])
            group = self.groups[q, engine]
            if rep < 1 or rep in group:
                raise ValueError("Repeated or invalid replicate")
            group[rep] = k
            if r["status"] != "captured":
                continue
            if any(r.get(key, "") not in ("", "0", "1") for key in ("named", "linked", "picked", "first")):
                raise ValueError("Scores must be 0, 1 or blank")
            if r.get("first") == "1" and r["picked"] != "1":
                raise ValueError("First requires an explicit recommendation")
            self.answers[k] = r
        if self.forced - set(self.questions):
            raise ValueError("Unknown restricted question ID")
        for row in read(citations, "run url"):
            k, url = row["run"], row["url"]
            r = self.answers.get(k)
            if (not r or row.get("id", r["id"]) != r["id"] or row.get("engine", r["engine"]) != r["engine"]
                    or row.get("turn", "1") != "1"):
                raise ValueError("Citation must match a captured first answer")
            d = domain(url)
            self.urls[url].add(k)
            self.domains[d].add(k)
            self.sources[k].add(d)
        self.discovery = {k for k, r in self.answers.items() if r["type"] != "branded"}
        self.other = {k for k in self.discovery if is_other(self.answers[k])}
        self.open = {k for k in self.other if self.answers[k]["id"] not in self.forced}

    def metadata(self, keys):
        return counts([self.answers[k] for k in keys])

    def metrics(self, keys):
        losses, available = keys & self.other, keys & self.open
        qs = sorted({self.answers[k]["id"] for k in available})
        cells = Counter((self.answers[k]["id"], self.answers[k]["engine"]) for k in available)
        products = Counter(p for k in losses
                           for p in {name.strip() for name in self.answers[k]["recommendations"].split("|")} if p)
        split = {}
        for engine in self.engines:
            cited = {k for k in keys & self.discovery if self.answers[k]["engine"] == engine}
            split["cited_" + engine] = len(cited)
            split["other_" + engine] = len(cited & losses)
        return {
            "discovery": len(keys & self.discovery), "branded": len(keys - self.discovery),
            "also_picked": self.metadata(keys & self.discovery)["picked"]["yes"],
            "other_picks": len(losses), "open_choices": len(available), "open_questions": len(qs),
            "repeated_pairs": sum(n >= 2 for n in cells.values()),
            "question_ids": " ".join(qs), "products": json.dumps(dict(sorted(products.items())), ensure_ascii=False),
            "runs": " ".join(sorted(keys)),
            **split,
        }

    def triple(self, pair):
        group = self.groups.get(pair, {})
        if sorted(group) != [1, 2, 3] or any(k not in self.answers for k in group.values()):
            return None
        keys = [group[i] for i in (1, 2, 3)]
        rows = [self.answers[k] for k in keys]
        modes = {self.proof.get(k, {}).get("mode", r.get("mode", "")).strip() for k, r in zip(keys, rows)}
        context = {(r.get("locale", ""), r.get("surface", ""), r.get("account_state", ""),
                    r.get("model", ""), self.proof.get(k, {}).get("prompt_sha256", "")) for k, r in zip(keys, rows)}
        if len(modes) != 1 or next(iter(modes)).lower() in ("", "unknown", "unavailable") or len(context) != 1:
            return None
        return (self.questions[pair[0]], modes, context), keys


def compare(current, prior):
    results = []
    for pair in sorted(current.groups.keys() | (prior.groups.keys() if prior else set())):
        q, engine = pair
        a, b = current.triple(pair), prior.triple(pair) if prior else None
        row = dict(id=q, engine=engine, change="no prior", old="", new="", added="", lost="")
        if current.questions.get(q, ("",))[0] == "branded":
            row["change"] = "branded"
        elif prior:
            row["change"] = "unmatched"
            if a and b and a[0] == b[0]:
                before = "".join(prior.answers[k]["picked"] for k in b[1])
                now = "".join(current.answers[k]["picked"] for k in a[1])
                if len(before) == len(now) == 3:
                    row.update(old=before, new=now, change={
                        ("000", "111"): "repeated gain", ("111", "000"): "repeated loss",
                        ("111", "111"): "stable", ("000", "000"): "stable",
                    }.get((before, now), "mixed"))
                    old = set().union(*(prior.sources[k] for k in b[1]))
                    new = set().union(*(current.sources[k] for k in a[1]))
                    row.update(added=" ".join(sorted(new - old)), lost=" ".join(sorted(old - new)))
        results.append(row)
    return results


def review(info, owned, competitor, attributable):
    name = info.get("brand_in_text", "unknown")
    kind = info.get("kind", "").lower()
    if owned:
        return "own page"
    if competitor or kind.startswith("vendor") or kind in {"competing product", "product or provider"}:
        return "provider research"
    if kind in {"catalogue", "forum", "community or creator", "directory", "platform"}:
        return "separate channel"
    verified = info.get("coverage", "")
    if verified and verified not in {"covered_accurate", "covered_wrong_facts", "missing_coverage", "unknown"}:
        raise ValueError("Unknown coverage decision")
    if verified in {"covered_accurate", "covered_wrong_facts", "missing_coverage"}:
        if not info.get("proof_ref", "").strip() or not info.get("checked_at", "").strip():
            raise ValueError("A manual coverage decision needs dated evidence")
        return {"covered_accurate": "monitor existing coverage",
                "covered_wrong_facts": "verify correction against canonical proof",
                "missing_coverage": "check editorial independence" if attributable else "diagnostic only"}[verified]
    if name == "yes":
        return "check accuracy"
    if not attributable:
        return "diagnostic only"
    if info.get("http_or_error") != "200" or name != "no match":
        return "verify coverage"
    if kind in {"comparison or review", "article", "editorial", "editorial/listicle"}:
        return "check editorial independence"
    return "research only"


def rank(row):
    return tuple(-row[k] for k in ("open_questions", "repeated_pairs", "open_choices", "other_picks"))


def tables(panel, owned, rivals, sources):
    def owned_misses(d, keys):
        return sum(panel.answers[k]["picked"] == "0" for k in keys & panel.discovery) if d in owned else ""

    pages = []
    by_domain = defaultdict(list)
    for u, keys in sorted(panel.urls.items()):
        d = domain(u)
        info = sources.get(u, {})
        bucket = review(info, d in owned, d in rivals, bool(keys & panel.open))
        row = dict(domain=d, url=u, review=bucket, owned_cited_not_picked=owned_misses(d, keys),
                   coverage=info.get("coverage") or "unknown", proof_ref=info.get("proof_ref", ""),
                   checked_at=info.get("checked_at", ""), brand_in_text=info.get("brand_in_text", "unknown"),
                   kind=info.get("kind", ""), **panel.metrics(keys))
        pages.append(row)
        by_domain[d].append(row)
    domains = []
    for d, keys in sorted(panel.domains.items()):
        best = min(by_domain[d], key=rank)
        domains.append(dict(domain=d, pages=len(by_domain[d]), owned=int(d in owned),
                            owned_cited_not_picked=owned_misses(d, keys), example_url=best["url"], example_review=best["review"], **panel.metrics(keys)))
    return sorted(domains, key=rank), sorted(pages, key=rank)


def questions(panel, targets, tickets, rivals):
    result = []
    for q, (kind, text, _) in sorted(panel.questions.items()):
        keys = {k for k, r in panel.answers.items() if r["id"] == q}
        scored = panel.metadata(keys)
        items = sorted({r["ticket"] for r in tickets if q in r["question_ids"].split() and r["ticket"]})
        target = targets.get(q, {})
        if target.get("question", text) != text:
            raise ValueError("A question map refers to different wording")
        route = target.get("path", "")
        scope = "branded" if kind == "branded" else "restricted" if q in panel.forced else "open"
        zero, exposed, unknown = [], [], []
        for engine in panel.engines:
            slots = set(panel.groups.get((q, engine), {}).values())
            observed = slots & keys
            if not slots or observed != slots or any(panel.answers[k].get("linked") not in ("0", "1") for k in observed):
                unknown.append(engine)
            elif all(panel.answers[k]["linked"] == "0" for k in observed):
                zero.append(engine)
                if any(panel.sources[k] & rivals for k in observed & panel.open):
                    exposed.append(engine)
        persona = target.get("buyer") or target.get("segment", "")
        fit = target.get("role_fit") or "unknown"
        decision = ""
        if exposed and persona:
            decision = {"missing": "check overlap before a new page",
                        "existing": "inspect current role page"}.get(fit, "verify role coverage")
        result.append(dict(id=q, question=text, scope=scope, cluster=target.get("cluster") or route,
                           persona=persona, role_fit=fit, role_review=decision,
                           zero_primary=" ".join(zero), unknown_primary=" ".join(unknown),
                           rival_co_cited_on_open_loss=" ".join(exposed),
                           path=route, tickets=" ".join(items), observed=len(keys),
                           planned=sum(len(g) for (p, _), g in panel.groups.items() if p == q),
                           scored=scored["picked"]["observed"], picked=scored["picked"]["yes"],
                           other_picks=len(keys & panel.other), open_choices=len(keys & panel.open),
                           runs=" ".join(sorted(keys))))
    return sorted(result, key=lambda r: -r["open_choices"])


def dashboard(summary, tables):
    # Keep the workbook portable. Inert text on every cell, even for untrusted titles.
    out = ["""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Buyer citation review</title>
<style>body{font:15px/1.5 system-ui;background:#f4f6ee;color:#16372f;margin:3vw}
h1{font:2.4em Georgia,serif}h2{font-size:1.25em}input{width:min(100%,420px);font:inherit;padding:9px;box-sizing:border-box}
section{overflow:auto;max-height:55vh}table{border-collapse:collapse;background:white;font-size:14px;width:100%}
th,td{padding:9px;text-align:left;vertical-align:top;border-bottom:1px solid #d1dcd5;white-space:pre;max-width:380px;overflow:auto}
th{background:#174c40;color:white;position:sticky;top:0}a{color:#186451}b{font-size:1.2em}
tr:hover{background:#ebf4df}</style><h1>Buyer citation review</h1>"""]
    score = summary["discovery"]["picked"]
    out.append(f'<b>{score["yes"]} / {score["observed"]} recommended</b> · '
               f'{summary["external_with_other_picks"]} external domains with other picks · '
               f'{summary["missing"]} missing answers')
    out.append("""<p>Each source counts once per answer. Open choices exclude restricted shortlists and
branded questions. Repeated pairs have two or more open losses on the same question and engine.
Review labels apply to the example URL. Cited counts every discovery answer using the source. Other counts only those choosing others without us. Zero primary requires complete linked scores for that question and engine. A rival citation on the same answer is a review lead. A citation alone cannot explain a decision.</p>
<label>Filter all tables <input type="search" id="search" placeholder="Domain, question ID or ticket"></label>""")
    for name, (fields, rows) in tables.items():
        out.append(f'<h2>{html.escape(name.title())} · {len(rows)}</h2><section><table><thead><tr>')
        out.extend(f"<th>{html.escape(k.replace('_', ' '))}</th>" for k in fields)
        out.append("</tr></thead><tbody>")
        for row in rows:
            out.append("<tr>")
            for k in fields:
                text = html.escape(str(row[k]))
                if k in ("example_url", "url"):
                    text = f'<a href="{text}" rel="nofollow noopener noreferrer" target="_blank">{text}</a>'
                out.append(f"<td>{text}</td>")
            out.append("</tr>")
        out.append("</tbody></table></section>")
    out.append("""<script>document.querySelector('#search').oninput=function(){
 const term=this.value.trim().toLowerCase()
 for(const row of document.querySelectorAll('tbody tr'))row.hidden=!row.textContent.toLowerCase().includes(term)
}</script></html>""")
    return "".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ledger", type=Path, required=True)
    p.add_argument("--citations", type=Path, required=True)
    p.add_argument("--owned", action="append", required=True, help="Owned domain, repeat for aliases")
    p.add_argument("--rival", action="append", default=[])
    p.add_argument("--restricted", action="append", default=[], help="ID restricted to named rivals")
    for opt in ("provenance", "sources", "targets", "tickets", "prior-ledger", "prior-citations", "prior-provenance"):
        p.add_argument("--" + opt, type=Path)
    p.add_argument("--out", type=Path, required=True, help="New folder for this run")
    p.add_argument("--run", required=True, help="YYYY-MM-DD-HHMM")
    args = p.parse_args(argv)
    datetime.strptime(args.run, "%Y-%m-%d-%H%M")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-\d{4}", args.run):
        p.error("Expected YYYY-MM-DD-HHMM")
    if bool(args.prior_ledger) != bool(args.prior_citations) or (args.prior_provenance and not args.prior_ledger):
        p.error("Supply both prior ledger and prior citations")
    panel = Panel(args.ledger, args.citations, args.provenance, args.restricted)
    prior = Panel(args.prior_ledger, args.prior_citations, args.prior_provenance, []) if args.prior_ledger else None
    owned = {domain("https://" + d) for d in args.owned}
    rivals = {domain("https://" + d) for d in args.rival}
    if owned & rivals:
        p.error("Conflicting domain ownership")
    sources = index(read(args.sources, "url brand_in_text kind http_or_error"), "url")
    targets = index(read(args.targets, "id path"), "id")
    tickets = read(args.tickets, "ticket question_ids")
    domains, pages = tables(panel, owned, rivals, sources)
    qs = questions(panel, targets, tickets, rivals)
    changes = compare(panel, prior)
    summary = {
        "run": args.run, "planned": len(panel.slots), "missing": len(panel.slots) - len(panel.answers),
        "discovery": panel.metadata(panel.discovery), "branded": panel.metadata(panel.answers.keys() - panel.discovery),
        "other_picks": len(panel.other), "open_choices": len(panel.open),
        "domains": len(domains), "pages": len(pages),
        "external_with_other_picks": sum(bool(r["other_picks"]) and not r["owned"] for r in domains),
        "external_open": sum(bool(r["open_choices"]) and not r["owned"] for r in domains),
        "changes": dict(Counter(r["change"] for r in changes)),
        "engines": {e: panel.metadata({k for k in panel.discovery if panel.answers[k]["engine"] == e})
                    for e in panel.engines},
        "owned": sorted(owned), "rivals": sorted(rivals), "restricted": sorted(panel.forced),
        "hashes": {key: hashlib.sha256(path.read_bytes()).hexdigest()
                   for key, path in vars(args).items() if isinstance(path, Path) and key != "out"},
    }
    metric_fields = list(panel.metrics(set()))
    outputs = {
        "domains": (["domain", "pages", "owned", "owned_cited_not_picked", "example_url", "example_review"] + metric_fields, domains),
        "pages": (["domain", "url", "review", "owned_cited_not_picked", "coverage", "proof_ref", "checked_at", "brand_in_text", "kind"] + metric_fields, pages),
        "questions": (list(qs[0]), qs), "comparisons": (list(changes[0]), changes),
    }
    report = dashboard(summary, outputs)
    args.out.mkdir(parents=True, exist_ok=False)
    for name, (fields, rows) in outputs.items():
        write_csv(args.out / f"{args.run}-{name}.csv", fields, rows)
    (args.out / f"{args.run}-summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (args.out / f"{args.run}-review.html").write_text(report, encoding="utf-8")
    return summary


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
