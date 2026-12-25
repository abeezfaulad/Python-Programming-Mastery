"""Calculate delay durations and average delay for late deliveries. Run with a JSON object on standard input."""

from __future__ import annotations

import json
import statistics
from datetime import datetime
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the delivery delay analyzer workflow."""
    late = [
        (
            x["id"],
            (
                datetime.fromisoformat(x["delivered_at"])
                - datetime.fromisoformat(x["promised_at"])
            ).total_seconds()
            / 3600,
        )
        for x in data["deliveries"]
        if x.get("delivered_at") and x["delivered_at"] > x["promised_at"]
    ]
    return {
        "late": late,
        "average_delay_hours": statistics.mean(v for _, v in late) if late else 0,
    }


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
