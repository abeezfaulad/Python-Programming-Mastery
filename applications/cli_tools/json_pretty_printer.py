"""Pretty-print a JSON-compatible object with sorted keys. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return json.dumps(
        data["value"],
        indent=int(data.get("indent", 2)),
        sort_keys=True,
        ensure_ascii=False,
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
