"""Convert an IPv4 address to its integer representation. Accepts a JSON object on standard input."""

from __future__ import annotations

import ipaddress
import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return int(ipaddress.IPv4Address(data["address"]))


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
