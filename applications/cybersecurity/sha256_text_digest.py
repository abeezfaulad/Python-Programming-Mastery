"""Calculate SHA-256 digests for supplied text values. Accepts a JSON object on standard input."""

from __future__ import annotations

import hashlib
import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        k: hashlib.sha256(v.encode()).hexdigest() for k, v in data["values"].items()
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
