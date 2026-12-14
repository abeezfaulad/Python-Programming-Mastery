"""Create a stable cache key from method, URL, and selected headers. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    parts=[data['method'].upper(),data['url'],json.dumps({k.lower():v for k,v in sorted(data.get('headers',{}).items())},sort_keys=True)]; return hashlib.sha256('|'.join(parts).encode()).hexdigest()


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
