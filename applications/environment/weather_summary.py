"""Summarize supplied daily temperature readings without forecasting. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
import statistics
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    v = list(map(float, data["temperatures"]))
    return {
        "min": min(v) if v else None,
        "max": max(v) if v else None,
        "mean": statistics.mean(v) if v else None,
        "range": max(v) - min(v) if v else None,
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
