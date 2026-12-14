"""Score alternatives using weighted criteria. Accepts one JSON object on standard input."""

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
    criteria=data['criteria']; alternatives=data['alternatives']; denom=sum(float(v) for v in criteria.values()); scores=[]
        for name,ratings in alternatives.items(): scores.append({'name':name,'score':sum(float(ratings[k])*float(w) for k,w in criteria.items())/denom if denom else 0})
        return sorted(scores,key=lambda x:x['score'],reverse=True)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
