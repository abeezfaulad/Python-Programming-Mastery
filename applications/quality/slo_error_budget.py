"""Calculate remaining error budget from an availability objective. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    total=int(data['requests']); errors=int(data['errors']); objective=float(data['objective_percent'])/100; allowed=total*(1-objective); return {'allowed_errors':allowed,'remaining':allowed-errors,'consumed_percent':100*errors/allowed if allowed else (100 if errors else 0)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
