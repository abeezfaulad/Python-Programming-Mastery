"""Test supplied bytes against a sequence of candidate text encodings. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    raw=bytes.fromhex(data['hex']); results=[]
        for enc in data.get('encodings',['utf-8','utf-16','latin-1']):
            try: results.append({'encoding':enc,'valid':True,'text':raw.decode(enc)})
            except UnicodeDecodeError: results.append({'encoding':enc,'valid':False})
        return results


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
