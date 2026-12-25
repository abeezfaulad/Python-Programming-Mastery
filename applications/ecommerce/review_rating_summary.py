"""Summarize review scores and rating distribution. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import statistics
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v = list(map(int, data["ratings"]))
    return {
        "average": statistics.mean(v) if v else None,
        "distribution": dict(sorted(Counter(v).items())),
        "count": len(v),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
