"""Filter events whose coordinates fall within a circular geofence. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    c=data['center']; r=float(data['radius_km']); return [e for e in data['events'] if 6371.0088*2*math.asin(math.sqrt(math.sin(math.radians(e['lat']-c[0])/2)**2+math.cos(math.radians(c[0]))*math.cos(math.radians(e['lat']))*math.sin(math.radians(e['lon']-c[1])/2)**2))<=r]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
