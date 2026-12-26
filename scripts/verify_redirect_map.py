#!/usr/bin/env python3
"""Verify a redirect map: one hop per URL, no loops, no dead ends.

Reads a CSV with at least `old_path,new_path` and checks every row against a
live host. Read-only: two GETs per row at most, no auth, no writes.

Usage:
    python3 scripts/verify_redirect_map.py seo/redirect-map.csv --base https://example.com
    python3 scripts/verify_redirect_map.py seo/redirect-map.csv --base https://example.com --json

Exit codes:
    0  every row passed
    1  at least one row failed
    3  input error
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from urllib.parse import urljoin, urlparse


@dataclass
class Row:
    old_path: str
    new_path: str
    extra: dict = field(default_factory=dict)


def read_map(path: str) -> list[Row]:
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not {"old_path", "new_path"} <= set(reader.fieldnames):
            raise ValueError("csv needs old_path and new_path columns")
        rows = []
        for raw in reader:
            old = (raw.get("old_path") or "").strip()
            new = (raw.get("new_path") or "").strip()
            if not old or not new:
                continue
            rows.append(Row(old_path=old, new_path=new, extra=dict(raw)))
        return rows


def request_once(url: str, method: str = "GET", timeout: float = 15.0) -> tuple[int, str]:
    """Return (status, location) without following redirects."""
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D401
            return None

    opener = urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, method=method, headers={"User-Agent": "redirect-map-check/1.0"})
    try:
        with opener.open(req, timeout=timeout) as response:
            return response.status, ""
    except urllib.error.HTTPError as error:
        return error.code, error.headers.get("Location", "") or ""
    except Exception:  # noqa: BLE001 - network failure is a reported state
        return 0, ""


def evaluate(row: Row, base: str, first: tuple[int, str], second: tuple[int, str] | None) -> dict:
    status, location = first
    result = {
        "old_path": row.old_path,
        "expected": row.new_path,
        "status": status,
        "location": location,
        "verdict": "FAIL",
        "reason": "",
    }
    if status == 0:
        result["reason"] = "no response"
        return result
    if status == 404 or status == 410:
        result["reason"] = "old URL dead, not redirected"
        return result
    if 300 <= status < 400:
        if not location:
            result["reason"] = "redirect without Location"
            return result
        target = urljoin(base + "/", location)
        expected = urljoin(base + "/", row.new_path)
        if urlparse(target).path.rstrip("/") != urlparse(expected).path.rstrip("/"):
            result["reason"] = f"redirects to {urlparse(target).path}, expected {row.new_path}"
            return result
        if second is None:
            result["reason"] = "destination not checked"
            return result
        dest_status, dest_location = second
        if 300 <= dest_status < 400:
            result["reason"] = f"chain: destination also redirects ({dest_status} to {dest_location})"
            return result
        if dest_status >= 400 or dest_status == 0:
            result["reason"] = f"destination returns {dest_status}"
            return result
        result["verdict"] = "PASS"
        result["reason"] = "single hop"
        return result
    if 200 <= status < 300:
        result["reason"] = "old URL serves content directly, no redirect"
        return result
    result["reason"] = f"unexpected status {status}"
    return result


def run(rows: list[Row], base: str) -> list[dict]:
    base = base.rstrip("/")
    results = []
    for row in rows:
        old_url = urljoin(base + "/", row.old_path.lstrip("/"))
        first = request_once(old_url)
        second = None
        if 300 <= first[0] < 400 and first[1]:
            second = request_once(urljoin(base + "/", first[1]))
        results.append(evaluate(row, base, first, second))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a redirect map is one hop per URL")
    parser.add_argument("csv_path")
    parser.add_argument("--base", required=True, help="origin to test against, e.g. https://example.com")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    try:
        rows = read_map(args.csv_path)
    except (OSError, ValueError) as error:
        print(f"input error: {error}", file=sys.stderr)
        return 3

    results = run(rows, args.base)
    failed = [r for r in results if r["verdict"] != "PASS"]

    if args.json:
        print(json.dumps({"base": args.base, "checked": len(results), "failed": len(failed), "results": results}, indent=2))
    else:
        for r in results:
            print(f"{r['verdict']:4s} {r['status']:3d} {r['old_path']} -> {r['expected']}  {r['reason']}")
        print(f"\nchecked={len(results)} failed={len(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
