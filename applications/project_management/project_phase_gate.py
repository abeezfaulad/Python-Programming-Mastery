"""Evaluate whether required phase exit criteria are satisfied. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    missing = [x for x in data["required"] if not data["evidence"].get(x)]
    return {"passed": not missing, "missing": missing}


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
