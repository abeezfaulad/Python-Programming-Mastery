"""readability grade estimator: a command-line utility for language engineering."""

from __future__ import annotations


def run(data):
    """Audit duplicate and blank identifiers without reordering input."""
    values = [
        str(x).strip() if x is not None else "" for x in data.get("identifiers", [])
    ]
    seen = set()
    duplicates = []
    blanks = []
    for i, value in enumerate(values):
        if not value:
            blanks.append(i)
        elif value in seen:
            duplicates.append({"index": i, "identifier": value})
        seen.add(value)
    return {
        "is_clean": not duplicates and not blanks,
        "duplicates": duplicates,
        "blank_indices": blanks,
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
