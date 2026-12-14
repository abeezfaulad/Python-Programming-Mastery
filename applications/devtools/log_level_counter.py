"""Count log records by severity label. Accepts one JSON object on standard input."""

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
    counts=Counter()
        for line in data['lines']:
            match=re.search(r'\b(DEBUG|INFO|WARNING|ERROR|CRITICAL)\b',line.upper())
            if match: counts[match.group(1)]+=1
        return dict(counts)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
