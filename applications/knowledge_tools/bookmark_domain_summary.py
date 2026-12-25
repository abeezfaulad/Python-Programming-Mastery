"""Count bookmarks by hostname. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import urllib.parse
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return dict(
        Counter(
            urllib.parse.urlsplit(x["url"]).hostname or "" for x in data["bookmarks"]
        )
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
