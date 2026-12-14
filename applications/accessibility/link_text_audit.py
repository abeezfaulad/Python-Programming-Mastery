"""Flag generic or empty link labels. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    bad={'click here','read more','here','more'}; return [{'href':x['href'],'text':x.get('text','').strip()} for x in data['links'] if not x.get('text','').strip() or x['text'].strip().casefold() in bad]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
