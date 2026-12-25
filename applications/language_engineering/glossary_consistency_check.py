"""glossary consistency check: a command-line utility for language engineering."""

from __future__ import annotations


def run(data):
    """Sort ISO dates and identify duplicate calendar dates."""
    from datetime import date

    parsed = [date.fromisoformat(x) for x in data.get("dates", [])]
    counts = {}
    for item in parsed:
        counts[item] = counts.get(item, 0) + 1
    return {
        "ordered": [x.isoformat() for x in sorted(parsed)],
        "duplicates": sorted(x.isoformat() for x, n in counts.items() if n > 1),
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
