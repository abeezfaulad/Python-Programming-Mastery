"""Compute cosine similarities between vectors. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    vectors=data['vectors']; return [[sum(a*b for a,b in zip(x,y))/(math.sqrt(sum(a*a for a in x))*math.sqrt(sum(b*b for b in y))) if sum(a*a for a in x)*sum(b*b for b in y) else 0.0 for y in vectors] for x in vectors]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
