"""Check service requests against response and resolution targets."""

from __future__ import annotations


def run(data):
    """Calculate a weighted mean and reject invalid weights."""
    pairs = [(float(r["value"]), float(r["weight"])) for r in data.get("records", [])]
    if any(w < 0 for _, w in pairs):
        raise ValueError("weights cannot be negative")
    total = sum(w for _, w in pairs)
    return {
        "weighted_mean": sum(v * w for v, w in pairs) / total if total else None,
        "weight_total": total,
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
