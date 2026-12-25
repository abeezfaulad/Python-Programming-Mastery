"""Count character n-grams in normalized text. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import re
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    t = re.sub(r"\s+", " ", data["text"].casefold())
    n = max(1, int(data.get("n", 3)))
    return Counter(t[i : i + n] for i in range(max(0, len(t) - n + 1))).most_common(
        int(data.get("limit", 20))
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
