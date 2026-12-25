"""Calculate safety stock from maximum and average demand and lead time. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return max(
        0,
        (float(data["max_daily_demand"]) * float(data["max_lead_days"]))
        - (float(data["average_daily_demand"]) * float(data["average_lead_days"])),
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
