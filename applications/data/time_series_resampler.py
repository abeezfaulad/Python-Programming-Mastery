"""Bucket timestamped numeric observations by day. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
import statistics
from collections import defaultdict
from datetime import datetime
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    groups = defaultdict(list)
    for row in data["rows"]:
        groups[datetime.fromisoformat(row["timestamp"]).date().isoformat()].append(
            float(row["value"])
        )
    return [
        {"date": k, "mean": statistics.mean(v), "count": len(v)}
        for k, v in sorted(groups.items())
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
