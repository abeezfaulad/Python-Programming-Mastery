"""Calculate on-time completion percentage. Accepts one JSON object on standard input."""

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
    rows=data['jobs']; on=sum(datetime.fromisoformat(x['completed_at'])<=datetime.fromisoformat(x['due_at']) for x in rows); return {'on_time':on,'total':len(rows),'percent':round(100*on/len(rows),2) if rows else 100.0}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
