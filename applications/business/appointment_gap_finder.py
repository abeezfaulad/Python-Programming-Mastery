"""Find gaps between sorted appointments. Accepts one JSON object on standard input."""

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
    items=sorted(data['appointments'],key=lambda x:x['start']); gaps=[]
        for a,b in zip(items,items[1:]):
            end=datetime.fromisoformat(a['end']); start=datetime.fromisoformat(b['start']); minutes=int((start-end).total_seconds()/60)
            if minutes>0: gaps.append({'from':end.isoformat(),'to':start.isoformat(),'minutes':minutes})
        return gaps


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
