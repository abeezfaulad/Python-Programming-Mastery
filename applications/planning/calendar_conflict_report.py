"""Find overlapping calendar events. Accepts one JSON object on standard input."""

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
    events=sorted(data['events'],key=lambda x:x['start']); conflicts=[]
        for i,a in enumerate(events):
            for b in events[i+1:]:
                if b['start']>=a['end']: break
                conflicts.append({'first':a['title'],'second':b['title']})
        return conflicts


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
