"""Summarize appointment slots by availability and clinician. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the appointment gap report workflow."""
    return {
        "available": sum(not x.get("booked") for x in data["slots"]),
        "booked": sum(bool(x.get("booked")) for x in data["slots"]),
        "by_clinician": dict(
            Counter(x["clinician"] for x in data["slots"] if x.get("booked"))
        ),
    }


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
