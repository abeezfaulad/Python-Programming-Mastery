"""Rank project risks by probability times impact. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return sorted(
        [
            {"risk": x["risk"], "score": float(x["probability"]) * float(x["impact"])}
            for x in data["risks"]
        ],
        key=lambda x: x["score"],
        reverse=True,
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
