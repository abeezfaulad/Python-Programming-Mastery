"""Rank categories by contribution and cumulative percentage. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    counts = Counter(data["categories"])
    total = sum(counts.values())
    out = []
    cumulative = 0
    for k, v in counts.most_common():
        cumulative += v
        out.append(
            {
                "category": k,
                "count": v,
                "share_percent": 100 * v / total if total else 0,
                "cumulative_percent": 100 * cumulative / total if total else 0,
            }
        )
    return out


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
