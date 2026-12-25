"""repeat purchase interval: a command-line utility for customer intelligence."""

from __future__ import annotations


def run(data):
    """Allocate indivisible units proportionally using largest remainders."""
    weights = {str(k): float(v) for k, v in data.get("weights", {}).items()}
    units = int(data.get("units", 0))
    if units < 0 or any(v < 0 for v in weights.values()):
        raise ValueError("units and weights must be non-negative")
    total = sum(weights.values())
    if not total:
        return {k: 0 for k in sorted(weights)}
    raw = {k: units * v / total for k, v in weights.items()}
    result = {k: int(v) for k, v in raw.items()}
    order = sorted(raw, key=lambda k: (-(raw[k] - result[k]), k))
    for key in order[: units - sum(result.values())]:
        result[key] += 1
    return result


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
