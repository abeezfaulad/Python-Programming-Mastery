"""Estimate delivery time from distance, speed, and stop delays. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    hours=float(data['distance_km'])/float(data['average_speed_kmh'])+float(data.get('stop_minutes',0))/60; start=datetime.fromisoformat(data['start']); return {'hours':hours,'eta':(start+timedelta(hours=hours)).isoformat()}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
