"""Identify topics not covered by any supplied note tags. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    covered = {tag for x in data["notes"] for tag in x.get("tags", [])}
    return sorted(set(data["topics"]) - covered)


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
