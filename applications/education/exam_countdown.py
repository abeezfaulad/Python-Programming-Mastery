"""Count days to an exam date and divide revision topics. Accepts one JSON object on standard input."""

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
    exam=date.fromisoformat(data['exam_date']); today=date.fromisoformat(data.get('today',date.today().isoformat())); days=(exam-today).days; topics=data['topics']; return {'days_remaining':days,'days_per_topic':round(max(0,days)/len(topics),1) if topics else 0}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
