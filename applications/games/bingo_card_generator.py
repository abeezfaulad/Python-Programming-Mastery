"""Generate a standard 5-column bingo card. Accepts one JSON object on standard input."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import random
import re
import statistics
import textwrap
import unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any

def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    rng=random.Random(data.get('seed',0)); ranges=[range(1,16),range(16,31),range(31,46),range(46,61),range(61,76)]; cols=[rng.sample(list(r),5) for r in ranges]; card=[[cols[c][r] for c in range(5)] for r in range(5)]; card[2][2]='FREE'; return card


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
