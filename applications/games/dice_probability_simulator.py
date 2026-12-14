"""Simulate dice rolls using a reproducible random seed. Accepts one JSON object on standard input."""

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
    rng=random.Random(data.get('seed',0)); sides=int(data.get('sides',6)); rolls=int(data['rolls']); counts=Counter(rng.randint(1,sides) for _ in range(rolls)); return {'counts':dict(sorted(counts.items())),'total':rolls}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
