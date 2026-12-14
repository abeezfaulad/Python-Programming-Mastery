"""Calculate the determinant of a 2x2 matrix. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    m=data['matrix']; return m[0][0]*m[1][1]-m[0][1]*m[1][0] if len(m)==2 and all(len(r)==2 for r in m) else (_ for _ in ()).throw(ValueError('expected a 2x2 matrix'))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
