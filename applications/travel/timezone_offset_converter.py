"""Convert a local time using explicit UTC offsets in minutes. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    local=datetime.fromisoformat(data['local_time']); source=timedelta(minutes=int(data['source_offset_minutes'])); target=timedelta(minutes=int(data['target_offset_minutes'])); utc=local-source; return (utc+target).isoformat()


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
