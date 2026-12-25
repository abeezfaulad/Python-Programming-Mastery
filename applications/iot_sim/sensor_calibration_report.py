"""Calculate before-and-after sensor calibration errors. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [
        {"sample": i, "error": float(v) - float(data["reference"][i])}
        for i, v in enumerate(data["measured"])
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
