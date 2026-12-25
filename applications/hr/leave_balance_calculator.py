"""Calculate remaining leave balances from annual allowance and usage. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        k: max(0, float(v["allowance"]) - float(v["used"]))
        for k, v in data["employees"].items()
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
