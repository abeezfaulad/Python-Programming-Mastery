"""Topologically order tasks or report a dependency cycle. Accepts one JSON object on standard input."""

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
    tasks=data['dependencies']; indegree={k:0 for k in tasks}; graph=defaultdict(list)
        for node,deps in tasks.items():
            for dep in deps: graph[dep].append(node); indegree[node]=indegree.get(node,0)+1
        queue=deque(k for k,v in indegree.items() if v==0); order=[]
        while queue:
            node=queue.popleft(); order.append(node)
            for nxt in graph[node]:
                indegree[nxt]-=1
                if indegree[nxt]==0: queue.append(nxt)
        return {'order':order,'has_cycle':len(order)!=len(indegree)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
