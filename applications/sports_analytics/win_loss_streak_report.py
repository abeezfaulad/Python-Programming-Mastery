"""Calculate current and longest win streaks from ordered results. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    out={}
        for team,results in data['results'].items():
            longest=current=0
            for result in results: current=current+1 if result=='W' else 0; longest=max(longest,current)
            out[team]={'current':current,'longest':longest}
        return out


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
