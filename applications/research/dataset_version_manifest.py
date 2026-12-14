"""Build a deterministic manifest for named dataset versions. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'dataset':x['name'],'version':x['version'],'records':int(x['records']),'checksum':hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()} for x in data['datasets']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
