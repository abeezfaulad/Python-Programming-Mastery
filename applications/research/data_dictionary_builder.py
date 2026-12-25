"""Build a compact data dictionary from field metadata. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [
        {
            "field": k,
            "type": v.get("type", "unknown"),
            "description": v.get("description", ""),
            "nullable": bool(v.get("nullable", True)),
        }
        for k, v in data["fields"].items()
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
