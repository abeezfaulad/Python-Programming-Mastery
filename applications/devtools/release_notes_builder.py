"""Group commit subjects by conventional commit category. Accepts one JSON object on standard input."""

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
    groups=defaultdict(list)
        for line in data['commits']:
            m=re.match(r'^(feat|fix|docs|refactor|test|build|ci|chore)(?:\([^)]*\))?:\s*(.+)$',line)
            groups[m.group(1) if m else 'other'].append(m.group(2) if m else line)
        return dict(groups)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
