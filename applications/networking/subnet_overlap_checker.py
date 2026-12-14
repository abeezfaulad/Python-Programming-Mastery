"""Detect overlapping IP networks in a supplied list. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    nets=[ipaddress.ip_network(x,strict=False) for x in data['networks']]; return [{'first':str(a),'second':str(b)} for i,a in enumerate(nets) for b in nets[i+1:] if a.overlaps(b)]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
