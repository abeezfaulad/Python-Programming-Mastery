"""Calculate ordered-versus-received quantity variance. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [
        {
            "po": x["po"],
            "variance": int(x["received"]) - int(x["ordered"]),
            "complete": int(x["received"]) >= int(x["ordered"]),
        }
        for x in data["orders"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
