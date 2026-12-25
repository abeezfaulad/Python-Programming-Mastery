"""Calculate punctuation characters per hundred characters. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import unicodedata
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    t = data["text"]
    count = sum(unicodedata.category(c).startswith("P") for c in t)
    return 100 * count / len(t) if t else 0.0


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
