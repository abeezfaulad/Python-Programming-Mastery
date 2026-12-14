"""Describe an IPv4 or IPv6 network and its usable address count. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    n=ipaddress.ip_network(data['cidr'],strict=False); return {'network':str(n.network_address),'broadcast':str(n.broadcast_address),'prefix':n.prefixlen,'num_addresses':n.num_addresses,'version':n.version}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
