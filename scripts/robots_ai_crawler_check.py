#!/usr/bin/env python3
"""Read-only robots.txt auditor for AI and search crawlers.

One HTTP GET per host. No authentication, no writes, no crawling.

Usage:
    python3 scripts/robots_ai_crawler_check.py example.com
    python3 scripts/robots_ai_crawler_check.py https://example.com --json

Exit codes:
    0  robots.txt fetched and parsed
    2  robots.txt missing (404): everything is allowed
    3  fetch failed
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request

SEARCH_CRAWLERS = (
    "Googlebot",
    "Bingbot",
    "OAI-SearchBot",
    "ChatGPT-User",
    "PerplexityBot",
    "Claude-SearchBot",
)
TRAINING_CRAWLERS = ("GPTBot", "ClaudeBot", "Google-Extended", "CCBot")

# Known AI answer surfaces that depend on a given index. Used only for context.
INDEX_FEEDS = {
    "Bingbot": "ChatGPT search, Copilot, DuckDuckGo",
    "Googlebot": "Google Search, AI Overviews, Gemini grounding",
    "PerplexityBot": "Perplexity answers",
}


def normalise(host: str) -> str:
    host = host.strip()
    if host.startswith(("http://", "https://")):
        host = host.split("://", 1)[1]
    return host.rstrip("/")


def fetch_robots(host: str, timeout: float = 15.0) -> tuple[int, str]:
    url = f"https://{host}/robots.txt"
    request = urllib.request.Request(url, headers={"User-Agent": "robots-audit/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as error:
        return error.code, ""
    except Exception:  # noqa: BLE001 - network failure is a reported state, not a crash
        return 0, ""


def parse_groups(text: str) -> list[dict]:
    groups: list[dict] = []
    current: dict | None = None
    in_agent_block = False
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        field, _, value = line.partition(":")
        field = field.strip().lower()
        value = value.strip()
        if field == "user-agent":
            if current is None or not in_agent_block:
                current = {"agents": [], "rules": []}
                groups.append(current)
                in_agent_block = True
            current["agents"].append(value)
        elif field in ("allow", "disallow"):
            in_agent_block = False
            if current is None:
                current = {"agents": ["*"], "rules": []}
                groups.append(current)
            current["rules"].append((field, value))
    return groups


def applies(group: dict, agent: str) -> bool:
    return any(a == "*" or a.lower() in agent.lower() for a in group["agents"])


def verdict_for(groups: list[dict], agent: str, path: str = "/") -> dict:
    """Longest-match robots evaluation for a single agent and path."""
    matching = [g for g in groups if applies(g, agent)]
    if not matching:
        return {"agent": agent, "verdict": "allowed", "rule": "no matching group"}

    best: tuple[int, str, str] | None = None
    for group in matching:
        for field, value in group["rules"]:
            if value == "":
                continue
            pattern = value.split("*", 1)[0].rstrip("$")
            if not path.startswith(pattern):
                continue
            length = len(pattern)
            if best is None or length > best[0]:
                best = (length, field, value)
            elif length == best[0] and field == "allow" and best[1] == "disallow":
                # On an equal-length tie the least restrictive rule wins, per the
                # robots exclusion protocol. Without this, a default-deny file with
                # a Googlebot allow would still read as blocked.
                best = (length, field, value)

    if best is None:
        return {"agent": agent, "verdict": "allowed", "rule": "no matching rule"}
    _, field, value = best
    return {
        "agent": agent,
        "verdict": "blocked" if field == "disallow" else "allowed",
        "rule": f"{field.capitalize()}: {value}",
    }


def default_deny(groups: list[dict]) -> bool:
    for group in groups:
        if any(a == "*" for a in group["agents"]):
            for field, value in group["rules"]:
                if field == "disallow" and value == "/":
                    has_allow_all = any(
                        f == "allow" and v == "/" for f, v in group["rules"]
                    )
                    return not has_allow_all
    return False


def sitemaps(text: str) -> list[str]:
    found = []
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if line.lower().startswith("sitemap:"):
            found.append(line.split(":", 1)[1].strip())
    return found


def audit(host: str) -> dict:
    status, body = fetch_robots(host)
    report: dict = {
        "host": host,
        "url": f"https://{host}/robots.txt",
        "status": status,
        "bytes": len(body),
    }
    if status == 404:
        report["summary"] = "robots.txt missing: all crawlers allowed, including AI crawlers"
        report["verdicts"] = [
            {"agent": a, "verdict": "allowed", "rule": "missing file"} 
            for a in SEARCH_CRAWLERS + TRAINING_CRAWLERS
        ]
        return report
    if status != 200:
        report["summary"] = "robots.txt could not be fetched; treat access state as unknown"
        return report

    groups = parse_groups(body)
    report["groups"] = len(groups)
    report["default_deny"] = default_deny(groups)
    report["sitemaps"] = sitemaps(body)
    report["verdicts"] = [
        verdict_for(groups, agent) for agent in SEARCH_CRAWLERS + TRAINING_CRAWLERS
    ]
    report["index_feeds"] = {
        agent: INDEX_FEEDS[agent] for agent in INDEX_FEEDS if agent in SEARCH_CRAWLERS
    }

    blocked_search = [
        v["agent"] for v in report["verdicts"]
        if v["verdict"] == "blocked" and v["agent"] in SEARCH_CRAWLERS
    ]
    if report["default_deny"]:
        report["summary"] = (
            "default-deny robots.txt: every crawler without an explicit allow is blocked, "
            f"including search and AI crawlers {blocked_search}"
        )
    elif blocked_search:
        report["summary"] = f"search or AI crawlers blocked: {blocked_search}"
    else:
        report["summary"] = "no search or AI crawler blocked at the root path"
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit robots.txt for AI crawler access")
    parser.add_argument("host", help="hostname or URL")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()

    report = audit(normalise(args.host))
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{report['url']} -> HTTP {report['status']}")
        print(report.get("summary", ""))
        for verdict in report.get("verdicts", []):
            print(f"  {verdict['verdict']:8s} {verdict['agent']:16s} {verdict['rule']}")
        for sitemap in report.get("sitemaps", []):
            print(f"  sitemap  {sitemap}")

    if report["status"] == 200:
        return 0
    if report["status"] == 404:
        return 2
    return 3


if __name__ == "__main__":
    sys.exit(main())
