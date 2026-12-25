"""Calculate a configurable hashlib digest of text. Accepts a JSON object on standard input."""

from __future__ import annotations

import hashlib
import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return hashlib.new(
        data.get("algorithm", "sha256"), data["text"].encode()
    ).hexdigest()


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
