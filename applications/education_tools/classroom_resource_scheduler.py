"""Detect overlapping bookings for shared classroom resources. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the classroom resource scheduler workflow."""
    items = sorted(data["bookings"], key=lambda x: x["start"])
    return [
        {
            "resource": x["resource"],
            "booking": x["id"],
            "conflict": any(
                y["resource"] == x["resource"]
                and y["id"] != x["id"]
                and x["start"] < y["end"]
                and y["start"] < x["end"]
                for y in items
            ),
        }
        for x in items
    ]


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
