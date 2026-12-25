"""Remove repeated messages using a supplied message ID. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    seen = set()
    out = []
    for x in data["messages"]:
        if x["message_id"] not in seen:
            seen.add(x["message_id"])
            out.append(x)
    return out


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
