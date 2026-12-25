"""Sort mixed IPv4 and IPv6 addresses numerically by version. Accepts a JSON object on standard input."""

from __future__ import annotations

import ipaddress
import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [
        str(x)
        for x in sorted(
            (ipaddress.ip_address(v) for v in data["addresses"]),
            key=lambda x: (x.version, int(x)),
        )
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
