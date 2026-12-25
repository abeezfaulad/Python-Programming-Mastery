"""Track condition and inspection metadata for civic assets."""

from __future__ import annotations


def run(data):
    """Count values on either side of a threshold."""
    field = data.get("field", "value")
    limit = float(data.get("threshold", 0))
    vals = [float(r[field]) for r in data.get("records", []) if field in r]
    return {
        "above": sum(v > limit for v in vals),
        "at_or_below": sum(v <= limit for v in vals),
        "threshold": limit,
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
