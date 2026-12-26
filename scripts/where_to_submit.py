#!/usr/bin/env python3
"""Read the dated local discovery snapshot. No submissions or network calls."""

import argparse
import csv
import json
from pathlib import Path


LEDGER = Path(__file__).resolve().parents[1] / 'assets/where-to-submit-20261212.csv'


def candidates(rows, product=None, audience=None, stage=None):
    """Return possible free leads, not verified or approved listings."""
    for row in rows:
        if not (row['coverage'] == 'MISSING' and row['review_lane'] == 'FREE_CHECK'
                and row['source_free'] == 'Yes' and row['source_state'] == 'live'
                and row['source_format'] in ('profile', 'launch', 'directory')
                and row['verification_status'] == 'UNVERIFIED_SOURCE_LEAD'
                and not row['prior_restrictions']):
            continue
        if any(value and value not in row[field].split('|') and row[field] != 'any'
               for value, field in ((product, 'source_products'), (audience, 'source_audience'),
                                    (stage, 'source_stage'))):
            continue
        yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--product', help='Exact source product tag, e.g. ai-tools')
    parser.add_argument('--audience', choices=('b2b', 'b2c'))
    parser.add_argument('--stage', choices=('released', 'early-stage', 'pre-release'))
    parser.add_argument('--lookup', help='Inspect one source ID including blocked or existing rows')
    parser.add_argument('--limit', type=int, default=10, help='First N records in source order (1–100)')
    args = parser.parse_args()
    if not 1 <= args.limit <= 100:
        parser.error('limit must be between 1 and 100')
    with LEDGER.open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    if args.lookup:
        if args.product or args.audience or args.stage:
            parser.error('use --lookup alone, without eligibility filters')
        matches = [r for r in rows if r['source_id'] == args.lookup]
        if not matches:
            parser.error('no such source ID in this snapshot')
    else:
        if args.product and args.product not in {
            p for r in rows for p in r['source_products'].split('|') if p not in ('any', 'unknown')
        }:
            parser.error('unknown product tag; check source_products in the CSV')
        matches = list(candidates(rows, args.product, args.audience, args.stage))
    print(json.dumps({'mode': 'inspection' if args.lookup else 'research',
                      'warning': 'Unverified source claims, not approval. Check eligibility and cost.',
                      'matches': len(matches), 'rows': matches[:args.limit]}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
