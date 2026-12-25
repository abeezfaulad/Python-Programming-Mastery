"""Compare archive member lists with an expected manifest."""

from __future__ import annotations


def run(data):
    """Calculate a ratio while representing a zero denominator as None."""
    n = float(data.get("numerator", 0))
    d = float(data.get("denominator", 0))
    return {"ratio": n / d if d else None, "numerator": n, "denominator": d}


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
