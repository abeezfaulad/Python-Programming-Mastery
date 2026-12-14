"""Rank suppliers by weighted delivery and quality scores. Accepts one JSON object on standard input."""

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
    weights=data.get('weights',{'delivery':0.5,'quality':0.5}); return sorted([{'supplier':x['name'],'score':sum(float(x[k])*float(w) for k,w in weights.items())} for x in data['suppliers']],key=lambda x:x['score'],reverse=True)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
