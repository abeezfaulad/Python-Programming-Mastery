"""Summarize numeric feedback ratings and common comments. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import statistics
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    ratings = list(map(float, data["ratings"]))
    return {
        "count": len(ratings),
        "average": statistics.mean(ratings) if ratings else None,
        "median": statistics.median(ratings) if ratings else None,
        "comments": Counter(data.get("comments", [])).most_common(5),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
