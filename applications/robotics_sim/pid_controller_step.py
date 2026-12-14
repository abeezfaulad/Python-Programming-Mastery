"""Calculate one discrete PID control output from error history. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    e=float(data['error']); prev=float(data.get('previous_error',0)); integral=float(data.get('integral',0))+e*float(data['dt']); derivative=(e-prev)/float(data['dt']) if float(data['dt']) else 0; return {'output':float(data['kp'])*e+float(data['ki'])*integral+float(data['kd'])*derivative,'integral':integral,'derivative':derivative}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
