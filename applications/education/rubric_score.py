"""Compute a rubric score from criterion ratings and weights. Accepts one JSON object on standard input."""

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
    rows=data['criteria']; weight=sum(float(x['weight']) for x in rows); score=sum(float(x['rating'])*float(x['weight']) for x in rows); return round(score/weight,2) if weight else None


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
