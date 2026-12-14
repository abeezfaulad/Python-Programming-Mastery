"""Find skipped heading levels in a supplied heading sequence. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    levels=list(map(int,data['levels'])); return [{'index':i,'from':levels[i-1],'to':v} for i,v in enumerate(levels[1:],1) if v>levels[i-1]+1]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
