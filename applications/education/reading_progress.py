"""Calculate reading pace and completion estimate. Accepts one JSON object on standard input."""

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
    pages=int(data['pages_read']); total=int(data['total_pages']); days=max(1,int(data['days'])); pace=pages/days; remaining=max(0,total-pages); return {'completion_percent':round(100*pages/total,1) if total else 0,'pages_per_day':round(pace,2),'estimated_days_left':math.ceil(remaining/pace) if pace else None}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
