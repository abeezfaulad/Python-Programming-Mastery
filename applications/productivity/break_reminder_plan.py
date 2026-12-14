"""Generate work/rest intervals for a work session. Accepts one JSON object on standard input."""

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
    work=int(data.get('work_minutes',50)); rest=int(data.get('rest_minutes',10)); total=int(data['total_minutes']); blocks=[]; elapsed=0
        while elapsed<total:
            duration=min(work,total-elapsed); blocks.append({'kind':'work','start':elapsed,'minutes':duration}); elapsed+=duration
            if elapsed<total: duration=min(rest,total-elapsed); blocks.append({'kind':'rest','start':elapsed,'minutes':duration}); elapsed+=duration
        return blocks


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
