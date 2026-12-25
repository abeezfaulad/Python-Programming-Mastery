"""Estimate reading time from a configurable words-per-minute rate. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
import math
import re
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    words = len(re.findall(r"\b\w+\b", data["text"]))
    wpm = max(1, int(data.get("words_per_minute", 220)))
    return {
        "words": words,
        "minutes": round(words / wpm, 2),
        "rounded_minutes": math.ceil(words / wpm),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
