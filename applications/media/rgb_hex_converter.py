"""Convert an RGB triplet to a hexadecimal color. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v=list(map(int,data['rgb'])); return '#'+''.join(f'{x:02X}' for x in v) if len(v)==3 and all(0<=x<=255 for x in v) else (_ for _ in ()).throw(ValueError('RGB values must be 0..255'))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
