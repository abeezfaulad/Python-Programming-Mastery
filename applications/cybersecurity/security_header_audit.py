"""Check a response-header mapping for common browser security headers."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    headers = {k.lower(): v for k, v in data["headers"].items()}
    required = [
        "content-security-policy",
        "x-content-type-options",
        "strict-transport-security",
        "referrer-policy",
        "x-frame-options",
    ]
    return {
        "present": {k: k in headers for k in required},
        "missing": [k for k in required if k not in headers],
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2))


if __name__ == "__main__":
    main()
