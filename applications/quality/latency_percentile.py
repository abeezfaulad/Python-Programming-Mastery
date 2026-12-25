"""Calculate a nearest-rank latency percentile. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import math
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v = sorted(map(float, data["latencies"]))
    p = min(100, max(0, float(data.get("percentile", 95))))
    return v[max(0, math.ceil(p / 100 * len(v)) - 1)] if v else None


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
