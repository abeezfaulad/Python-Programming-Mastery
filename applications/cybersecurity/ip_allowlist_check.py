"""Check whether an IP address belongs to any supplied CIDR allowlist. Accepts a JSON object on standard input."""

from __future__ import annotations

import ipaddress
import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    address = ipaddress.ip_address(data["address"])
    nets = [ipaddress.ip_network(x, strict=False) for x in data["allowlist"]]
    return {"allowed": any(address in n for n in nets), "address": str(address)}


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
