"""Calculate current and longest consecutive true streaks. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    result = {}
    for name, days in data["habits"].items():
        longest = current = 0
        for done in days:
            current = current + 1 if done else 0
            longest = max(longest, current)
        result[name] = {"current_streak": current, "longest_streak": longest}
    return result


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
