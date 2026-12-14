"""Classify addresses using Python's standard IP address flags. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'ip':x,'private':ipaddress.ip_address(x).is_private,'global':ipaddress.ip_address(x).is_global,'loopback':ipaddress.ip_address(x).is_loopback} for x in data['addresses']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
