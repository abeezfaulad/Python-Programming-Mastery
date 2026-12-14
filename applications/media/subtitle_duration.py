"""Calculate subtitle cue duration from two SRT timestamps. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    parse=lambda s: ((int(s[0:2])*60+int(s[3:5]))*60+int(s[6:8]))*1000+int(s[9:12]); return parse(data['end'])-parse(data['start'])


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
