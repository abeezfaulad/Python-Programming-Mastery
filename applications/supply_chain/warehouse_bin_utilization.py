"""Calculate occupied warehouse capacity by bin. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [
        {
            "bin": x["bin"],
            "utilization_percent": 100 * float(x["used"]) / float(x["capacity"])
            if float(x["capacity"])
            else None,
        }
        for x in data["bins"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
