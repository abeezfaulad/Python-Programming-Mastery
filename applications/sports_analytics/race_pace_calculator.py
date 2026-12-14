"""Calculate average pace per kilometre from a race time. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    seconds=float(data['total_seconds']); km=float(data['distance_km']); pace=seconds/km if km>0 else None; return {'seconds_per_km':pace,'formatted':f'{int(pace//60):02d}:{int(pace%60):02d}' if pace is not None else None}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
