"""Validate unique device identifiers and required metadata. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    ids = [x["id"] for x in data["devices"]]
    missing = [
        x["id"] for x in data["devices"] if not x.get("model") or not x.get("location")
    ]
    return {"unique_ids": len(ids) == len(set(ids)), "missing_metadata": missing}


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
