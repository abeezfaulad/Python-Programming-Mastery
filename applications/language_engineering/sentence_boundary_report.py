"""sentence boundary report: a command-line utility for language engineering."""

from __future__ import annotations


def run(data):
    """Detect adjacent changes exceeding an absolute threshold."""
    values = [float(x) for x in data.get("values", [])]
    threshold = float(data.get("threshold", 0))
    changes = []
    for i, (old, new) in enumerate(zip(values, values[1:]), 1):
        delta = new - old
        if abs(delta) >= threshold:
            changes.append(
                {"position": i, "previous": old, "current": new, "delta": delta}
            )
    return {
        "changes": changes,
        "largest_delta": max(
            (abs(b - a) for a, b in zip(values, values[1:])), default=None
        ),
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
