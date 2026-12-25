"""Group delivery parcels by route and count each route's load. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import defaultdict
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    groups = defaultdict(list)
    for p in data["parcels"]:
        groups[p["route"]].append(p["tracking_id"])
    return {k: {"count": len(v), "tracking_ids": v} for k, v in groups.items()}


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
