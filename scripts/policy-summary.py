#!/usr/bin/env python3
"""Starter learning template: summarise an AI usage policy CSV.

Usage:
    python3 scripts/policy-summary.py ai-usage-policy-template.csv
    python3 scripts/policy-summary.py ai-usage-policy-template.csv --as-of 2026-12-08

Reads a CSV with columns: rule_id, category, rule, applies_to, owner,
status, review_date, note.
Category must be one of: Scope, Data Protection, Approval,
Verification, Training, Review. Status must be one of: Active,
Draft, Under Review, Retired. Prints the total rules, the counts by
category and by status, the rules due for review as of the reference
date, and the rules with no owner. Sample data only; it is not a
production tool. Always verify the rules against the real policy
before trusting them.
"""
import argparse
import csv
import datetime
import sys
from collections import defaultdict

VALID_CATEGORIES = ("Scope", "Data Protection", "Approval",
                    "Verification", "Training", "Review")
VALID_STATUSES = ("Active", "Draft", "Under Review", "Retired")


def parse_date(text, line_no):
    if not text.strip():
        return None
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        print(f"Line {line_no}: bad date {text!r} (expected YYYY-MM-DD)",
              file=sys.stderr)
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to the policy CSV")
    parser.add_argument("--as-of", default=None,
                        help="Reference date YYYY-MM-DD (default: today)")
    args = parser.parse_args()

    if args.as_of:
        try:
            today = datetime.date.fromisoformat(args.as_of)
        except ValueError:
            print(f"Bad --as-of date {args.as_of!r} (expected YYYY-MM-DD)",
                  file=sys.stderr)
            return 2
    else:
        today = datetime.date.today()

    rows = []
    errors = []
    with open(args.csv_file, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        expected = {"rule_id", "category", "rule", "applies_to", "owner",
                    "status", "review_date", "note"}
        if set(reader.fieldnames or []) != expected:
            print(f"Unexpected columns: {reader.fieldnames}", file=sys.stderr)
            print(f"Expected: {sorted(expected)}", file=sys.stderr)
            return 2
        for line_no, row in enumerate(reader, start=2):
            if row["category"] not in VALID_CATEGORIES:
                errors.append(f"Line {line_no}: bad category {row['category']!r}")
            if row["status"] not in VALID_STATUSES:
                errors.append(f"Line {line_no}: bad status {row['status']!r}")
            row["_review"] = parse_date(row["review_date"], line_no)
            rows.append(row)

    if errors:
        print("Problems found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total = len(rows)
    by_category = defaultdict(int)
    by_status = defaultdict(int)
    for row in rows:
        by_category[row["category"]] += 1
        by_status[row["status"]] += 1

    due = [r for r in rows
           if r["status"] in ("Active", "Under Review")
           and r["_review"] and r["_review"] <= today]
    no_owner = [r for r in rows if not r["owner"].strip()]

    print(f"AI usage policy summary (as of {today})")
    print(f"Total rules: {total}")
    print("By category:")
    for category in VALID_CATEGORIES:
        print(f"  {category}: {by_category[category]}")
    print("By status:")
    for status in VALID_STATUSES:
        print(f"  {status}: {by_status[status]}")
    print(f"Rules due for review: {len(due)}")
    for r in due:
        print(f"  {r['rule_id']} — {r['rule']} (review due {r['review_date']}, "
              f"owner {r['owner'] or 'unassigned'})")
    print(f"Rules with no owner: {len(no_owner)}")
    for r in no_owner:
        print(f"  {r['rule_id']} — {r['rule']} ({r['category']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
