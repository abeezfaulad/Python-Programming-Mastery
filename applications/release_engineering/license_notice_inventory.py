"""Inventory license declarations and notice requirements."""

from __future__ import annotations


def run(data):
    """Group and rank numeric totals by category."""
    totals = {}
    for row in data.get("records", []):
        key = str(row.get("category", "uncategorized"))
        totals[key] = totals.get(key, 0.0) + float(row.get("amount", 0))
    return dict(sorted(totals.items(), key=lambda item: (-item[1], item[0])))


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
