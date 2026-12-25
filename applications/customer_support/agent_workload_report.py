"""Count open tickets assigned to each support agent. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return dict(
        Counter(
            x["agent"]
            for x in data["tickets"]
            if x["status"] not in ("closed", "resolved")
        )
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
