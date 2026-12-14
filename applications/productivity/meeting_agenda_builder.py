"""Allocate meeting time proportionally across agenda items. Accepts one JSON object on standard input."""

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
    items=data['items']; total=int(data['minutes']); weights=sum(float(x.get('priority',1)) for x in items); result=[]
        for x in items: result.append({'topic':x['topic'],'minutes':round(total*float(x.get('priority',1))/weights) if weights else 0})
        return result


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
