"""Summarize experiment completion by status and owner. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        "status": dict(Counter(x["status"] for x in data["experiments"])),
        "owner": dict(Counter(x["owner"] for x in data["experiments"])),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
