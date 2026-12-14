"""Calculate a trip's fuel, toll, and driver cost. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    fuel=float(data['distance_km'])/float(data['km_per_litre'])*float(data['fuel_price']); toll=float(data.get('tolls',0)); driver=float(data.get('driver_hours',0))*float(data.get('hourly_rate',0)); return {'fuel':fuel,'tolls':toll,'driver':driver,'total':fuel+toll+driver}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
