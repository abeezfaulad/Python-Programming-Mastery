"""List shipments with exception statuses or delayed arrival. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [
        x
        for x in data["shipments"]
        if x.get("exception")
        or (x.get("eta") and x.get("actual_arrival") and x["actual_arrival"] > x["eta"])
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
