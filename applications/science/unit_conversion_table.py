"""Convert values using supplied multiplicative base-unit factors. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        k: float(v) * float(data["factors"][k])
        for k, v in data["values"].items()
        if k in data["factors"]
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
