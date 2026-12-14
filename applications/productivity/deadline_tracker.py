"""Classify tasks by overdue, due soon, or later. Accepts one JSON object on standard input."""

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
    today=date.fromisoformat(data.get('today',date.today().isoformat())); out=[]
        for task in data['tasks']:
            due=date.fromisoformat(task['due']); days=(due-today).days; out.append({'task':task['task'],'days_left':days,'status':'overdue' if days<0 else ('due_soon' if days<=3 else 'upcoming')})
        return out


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
