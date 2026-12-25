"""Assign household chores in round-robin order. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    people = data["people"]
    chores = data["chores"]
    return (
        [{"chore": c, "person": people[i % len(people)]} for i, c in enumerate(chores)]
        if people
        else []
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
