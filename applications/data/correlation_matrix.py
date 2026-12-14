"""Compute pairwise Pearson correlations for numeric columns. Accepts one JSON object on standard input."""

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
    cols=data['columns']; names=list(cols); out={}
        for a in names:
            out[a]={}
            for b in names:
                x=list(map(float,cols[a])); y=list(map(float,cols[b])); mx=statistics.mean(x); my=statistics.mean(y); den=math.sqrt(sum((v-mx)**2 for v in x)*sum((v-my)**2 for v in y)); out[a][b]=sum((u-mx)*(v-my) for u,v in zip(x,y))/den if den else None
        return out


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
