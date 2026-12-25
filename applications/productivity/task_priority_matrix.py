"""Rank tasks by impact divided by effort. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    return sorted(
        data["tasks"],
        key=lambda x: float(x["impact"]) / max(float(x["effort"]), 0.01),
        reverse=True,
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
