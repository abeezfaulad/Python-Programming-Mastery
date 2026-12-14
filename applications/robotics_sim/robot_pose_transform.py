"""Translate and rotate a 2D point by a pose transform. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    x,y=map(float,data['point']); tx,ty=map(float,data['translation']); a=math.radians(float(data['rotation_degrees'])); return [tx+x*math.cos(a)-y*math.sin(a),ty+x*math.sin(a)+y*math.cos(a)]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
