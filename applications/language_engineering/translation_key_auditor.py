"""translation key auditor: a command-line utility for language engineering."""

from __future__ import annotations


def run(data):
    """Compute a trailing moving average for a positive window size."""
    values = [float(x) for x in data.get("values", [])]
    window = int(data.get("window", 3))
    if window < 1:
        raise ValueError("window must be positive")
    return [
        sum(values[i : i + window]) / window
        for i in range(max(0, len(values) - window + 1))
    ]


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
