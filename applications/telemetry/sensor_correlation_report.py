"""Calculate Pearson correlation between two sensor streams. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    x=list(map(float,data['x'])); y=list(map(float,data['y'])); mx=statistics.mean(x); my=statistics.mean(y); den=math.sqrt(sum((v-mx)**2 for v in x)*sum((v-my)**2 for v in y)); return sum((a-mx)*(b-my) for a,b in zip(x,y))/den if den and len(x)==len(y) else None


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
