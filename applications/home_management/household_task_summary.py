"""Summarize tasks by status and assignee. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        "by_status": dict(Counter(x["status"] for x in data["tasks"])),
        "by_assignee": dict(Counter(x["assignee"] for x in data["tasks"])),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
