"""Parse an SRT timestamp into milliseconds. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    m=re.fullmatch(r'(\d{2}):(\d{2}):(\d{2}),(\d{3})',data['timestamp']); return (((int(m[1])*60+int(m[2]))*60+int(m[3]))*1000+int(m[4])) if m else (_ for _ in ()).throw(ValueError('invalid SRT timestamp'))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
