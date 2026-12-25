"""Calculate type-token ratio for a text sample. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import re
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    words = re.findall(r"\b[\w\']+\b", data["text"].lower())
    return len(set(words)) / len(words) if words else 0.0


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
