"""Expand and validate comma-separated port numbers and ranges. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    ports=sorted({p for part in data['spec'].split(',') for p in (range(int(part.split('-')[0]),int(part.split('-')[1])+1) if '-' in part else [int(part)])}); return ports if all(1<=p<=65535 for p in ports) else (_ for _ in ()).throw(ValueError('port outside 1..65535'))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
