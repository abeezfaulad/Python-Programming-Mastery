"""cohort retention curve: a command-line utility for customer intelligence."""

from __future__ import annotations


def run(data):
    """Summarize a numeric series with interpolated quartiles."""
    values = sorted(float(v) for v in data.get("values", []))
    if not values:
        return {"count": 0, "min": None, "median": None, "max": None}

    def q(p):
        x = (len(values) - 1) * p
        i = int(x)
        j = min(i + 1, len(values) - 1)
        return values[i] + (values[j] - values[i]) * (x - i)

    return {
        "count": len(values),
        "min": values[0],
        "median": q(0.5),
        "q1": q(0.25),
        "q3": q(0.75),
        "max": values[-1],
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
