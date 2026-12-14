"""Map incoming CSV headers to canonical field names. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    mapping={k.casefold().strip():v for k,v in data['mapping'].items()}; return {h:mapping.get(h.casefold().strip(),h) for h in data['headers']}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
