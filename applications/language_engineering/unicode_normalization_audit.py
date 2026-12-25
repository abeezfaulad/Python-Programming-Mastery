"""unicode normalization audit: a command-line utility for language engineering."""

from __future__ import annotations


def run(data):
    """Return a deterministic frequency distribution."""
    from collections import Counter

    counts = Counter(str(x) for x in data.get("values", []))
    total = sum(counts.values())
    return [
        {"key": k, "count": v, "share": v / total if total else 0.0}
        for k, v in sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    ]


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
