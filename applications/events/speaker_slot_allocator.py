"""Assign speakers to sequential time slots. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    start=datetime.fromisoformat(data['start']); duration=int(data['minutes_per_speaker']); return [{'speaker':s,'start':(start+timedelta(minutes=i*duration)).isoformat(),'end':(start+timedelta(minutes=(i+1)*duration)).isoformat()} for i,s in enumerate(data['speakers'])]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
