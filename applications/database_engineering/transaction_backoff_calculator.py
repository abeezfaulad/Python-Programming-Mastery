"""Calculate capped exponential transaction retry delays."""

from __future__ import annotations


def run(data):
    """Deduplicate JSON-compatible records preserving their first occurrence."""
    import json

    seen = set()
    result = []
    for row in data.get("records", []):
        key = json.dumps(row, sort_keys=True, default=str)
        if key not in seen:
            seen.add(key)
            result.append(row)
    return {
        "records": result,
        "duplicates_removed": len(data.get("records", [])) - len(result),
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
