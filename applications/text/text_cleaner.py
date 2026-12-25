"""Normalize whitespace and remove configurable punctuation. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
import re
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    text = data["text"]
    text = re.sub(r"\s+", " ", text).strip()
    return text.translate(str.maketrans("", "", data.get("remove_chars", "")))


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
