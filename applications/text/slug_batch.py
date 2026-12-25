"""Create URL-safe slugs for a list of titles. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
import re
import unicodedata
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    return [
        re.sub(
            r"[^a-z0-9]+",
            "-",
            unicodedata.normalize("NFKD", x).encode("ascii", "ignore").decode().lower(),
        ).strip("-")
        for x in data["titles"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
