"""Normalize and deduplicate comma-separated port values and ranges. Accepts one JSON object on standard input."""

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
    ports=set()
        for part in data['spec'].split(','):
            if '-' in part:
                a,b=map(int,part.split('-',1)); ports.update(range(a,b+1))
            elif part.strip(): ports.add(int(part))
        if any(p<1 or p>65535 for p in ports): raise ValueError('ports must be 1..65535')
        return sorted(ports)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
