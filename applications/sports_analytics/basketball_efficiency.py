"""Calculate a basic box-score efficiency metric. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    s=data['stats']; return int(s['points'])+int(s['rebounds'])+int(s['assists'])+int(s['steals'])+int(s['blocks'])-int(s['missed_field_goals'])-int(s['missed_free_throws'])-int(s['turnovers'])


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
