"""Format a byte count using binary units. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    n=float(data['bytes']); units=['B','KiB','MiB','GiB','TiB']; i=0
    while n>=1024 and i<len(units)-1: n/=1024; i+=1
    return f'{n:.2f} {units[i]}'


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
