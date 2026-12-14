"""Grade a multiple-choice quiz against an answer key. Accepts one JSON object on standard input."""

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
    answers=data['answers']; key=data['key']; results=[{'question':i+1,'correct':a==key[i]} for i,a in enumerate(answers)]; return {'score':sum(x['correct'] for x in results),'total':len(key),'results':results}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
