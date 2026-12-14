"""Create a round-robin fixture schedule using a circle rotation. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    teams=list(data['teams']); teams+=['BYE'] if len(teams)%2 else []; rounds=[]
        for _ in range(len(teams)-1): rounds.append([(teams[i],teams[-1-i]) for i in range(len(teams)//2)]); teams=[teams[0],teams[-1],*teams[1:-1]]
        return rounds


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
