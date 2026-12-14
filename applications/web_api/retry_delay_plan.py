"""Generate bounded exponential retry delays with optional jitter. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    rng=random.Random(data.get('seed',0)); base=float(data.get('base_seconds',1)); cap=float(data.get('cap_seconds',60)); return [min(cap,base*2**i)*(rng.uniform(0.8,1.2) if data.get('jitter') else 1) for i in range(max(0,int(data['attempts'])))]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
