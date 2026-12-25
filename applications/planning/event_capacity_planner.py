"""Calculate available event capacity and waitlist size. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    capacity = int(data["capacity"])
    registered = len(data["attendees"])
    return {
        "confirmed": min(capacity, registered),
        "waitlist": max(0, registered - capacity),
        "spaces": max(0, capacity - registered),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
