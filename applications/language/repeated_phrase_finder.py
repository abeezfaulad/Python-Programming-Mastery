"""Find repeated adjacent word phrases of a chosen length. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import re
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    words = re.findall(r"\b\w+\b", data["text"].lower())
    n = max(1, int(data.get("length", 2)))
    counts = Counter(tuple(words[i : i + n]) for i in range(max(0, len(words) - n + 1)))
    return [(" ".join(k), v) for k, v in counts.items() if v > 1]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
