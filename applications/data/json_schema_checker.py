"""Check required keys and primitive value types in a JSON object. Accepts one JSON object on standard input."""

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
    obj=data['object']; rules=data['schema']; errors=[]
        for key,kind in rules.items():
            if key not in obj: errors.append(f'missing: {key}')
            elif kind=='string' and not isinstance(obj[key],str): errors.append(f'{key}: expected string')
            elif kind=='number' and (isinstance(obj[key],bool) or not isinstance(obj[key],(int,float))): errors.append(f'{key}: expected number')
            elif kind=='list' and not isinstance(obj[key],list): errors.append(f'{key}: expected list')
        return {'valid':not errors,'errors':errors}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
