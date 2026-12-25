"""segment migration report: a command-line utility for customer intelligence."""

from __future__ import annotations


def run(data):
    """Calculate percentile ranks, averaging tied positions."""
    values = [float(x) for x in data.get("values", [])]
    result = []
    for value in values:
        less = sum(x < value for x in values)
        equal = sum(x == value for x in values)
        result.append(
            100 * (less + (equal - 1) / 2) / (len(values) - 1)
            if len(values) > 1
            else 100.0
        )
    return result


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
