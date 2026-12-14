"""Build a discrete frequency and relative-frequency table. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    counts=Counter(data['values']); total=sum(counts.values()); return [{'value':k,'count':v,'relative_frequency':v/total if total else 0} for k,v in sorted(counts.items(),key=lambda x:str(x[0]))]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
