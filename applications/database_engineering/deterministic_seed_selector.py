"""Select deterministic seed records using a fixed seed."""

from __future__ import annotations


def run(data):
    """Detect overlaps among half-open numeric intervals."""
    items = sorted(
        (float(a), float(b), i) for i, (a, b) in enumerate(data.get("intervals", []))
    )
    if any(b < a for a, b, _ in items):
        raise ValueError("interval end precedes start")
    pairs = []
    for pos, (a, b, i) in enumerate(items):
        for c, d, j in items[pos + 1 :]:
            if c >= b:
                break
            pairs.append([i, j])
    return {"overlaps": pairs, "count": len(pairs)}


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
