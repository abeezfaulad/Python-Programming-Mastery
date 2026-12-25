"""Check whether each address is inside a given CIDR network."""

from __future__ import annotations

import ipaddress
import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    network = ipaddress.ip_network(data["network"], strict=False)
    return {ip: ipaddress.ip_address(ip) in network for ip in data["addresses"]}


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2))


if __name__ == "__main__":
    main()
