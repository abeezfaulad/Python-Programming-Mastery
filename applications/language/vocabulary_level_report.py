"""Summarize word lengths as a rough descriptive statistic. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    words=re.findall(r'\b\w+\b',data['text']); lengths=[len(w) for w in words]; return {'words':len(words),'average_word_length':statistics.mean(lengths) if lengths else 0,'long_words':sum(n>=8 for n in lengths)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
