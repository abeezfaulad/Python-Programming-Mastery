"""Calculate z-scores using population standard deviation. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import statistics
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v = list(map(float, data["values"]))
    mu = statistics.mean(v) if v else 0
    sd = statistics.pstdev(v) if len(v) > 1 else 0
    return [(x - mu) / sd if sd else 0.0 for x in v]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
