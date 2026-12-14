"""Score required-field completeness across records. Accepts one JSON object on standard input."""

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
    rows=data['records']; required=data['required']; total=len(rows)*len(required); present=sum(r.get(k) not in (None,'') for r in rows for k in required); return {'score':round(100*present/total,2) if total else 100.0,'missing':total-present}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
