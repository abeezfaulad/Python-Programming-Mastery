"""Summarize audit events by action, actor, and outcome. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        "actions": dict(Counter(x["action"] for x in data["events"])),
        "actors": dict(Counter(x["actor"] for x in data["events"])),
        "outcomes": dict(Counter(x["outcome"] for x in data["events"])),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
