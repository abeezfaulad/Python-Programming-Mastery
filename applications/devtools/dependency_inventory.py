"""Summarize declared package requirements by normalized package name. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
import re
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    return sorted(
        {
            re.split(r"[<>=!~;\[]", x.strip())[0].lower().replace("_", "-")
            for x in data["requirements"]
            if x.strip() and not x.lstrip().startswith("#")
        }
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
