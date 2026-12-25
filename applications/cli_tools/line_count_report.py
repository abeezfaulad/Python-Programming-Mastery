"""Count lines, words, and characters in text. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    t = data["text"]
    return {"lines": len(t.splitlines()), "words": len(t.split()), "characters": len(t)}


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
