"""Extract frequent non-stopword tokens from text. Accepts one JSON object on standard input."""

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
    words=re.findall(r'[\w\-]+',data['text'].lower()); stop=set(data.get('stopwords',[])); counts=Counter(w for w in words if w not in stop); return counts.most_common(int(data.get('limit',10)))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
