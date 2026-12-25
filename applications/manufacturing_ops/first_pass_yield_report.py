"""Calculate first-pass yield from inspected and accepted counts."""

from __future__ import annotations


def run(data):
    """Aggregate numeric values with count and extrema."""
    field = data.get("field", "amount")
    values = [float(r[field]) for r in data.get("records", []) if field in r]
    return {
        "count": len(values),
        "total": sum(values),
        "minimum": min(values) if values else None,
        "maximum": max(values) if values else None,
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
