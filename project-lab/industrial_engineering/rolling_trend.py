"""industrial engineering rolling trend: domain-specific analysis utility."""

from __future__ import annotations

import json
import statistics
import sys

DOMAIN = "industrial_engineering"
PROJECT = "rolling_trend"


def run(data: dict) -> dict:
    """Run this project's focused analysis."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    values = [float(x) for x in data.get("values", [])]
    window = int(data.get("window", 3))
    if window < 1:
        raise ValueError("window must be positive")
    means = [
        statistics.fmean(values[i : i + window])
        for i in range(max(0, len(values) - window + 1))
    ]
    result = {
        "window": window,
        "rolling_mean": means,
        "direction": "rising"
        if len(means) > 1 and means[-1] > means[0]
        else "falling"
        if len(means) > 1 and means[-1] < means[0]
        else "stable",
    }
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
