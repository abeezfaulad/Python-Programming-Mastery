"""Create SHA-256 checksums for supplied text payloads. Accepts one JSON object on standard input."""

from __future__ import annotations

import hashlib
import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    return {
        name: hashlib.sha256(value.encode()).hexdigest()
        for name, value in data["files"].items()
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
