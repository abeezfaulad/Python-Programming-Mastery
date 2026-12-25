"""Replace participant identifiers with deterministic pseudonyms. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        f"participant_{i:04d}": v
        for i, (_, v) in enumerate(sorted(data["responses"].items()), 1)
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
