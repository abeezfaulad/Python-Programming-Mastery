"""Fit a simple least-squares line to paired observations. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    x=list(map(float,data['x'])); y=list(map(float,data['y'])); mx=statistics.mean(x); my=statistics.mean(y); den=sum((v-mx)**2 for v in x); slope=sum((a-mx)*(b-my) for a,b in zip(x,y))/den if den else 0; return {'slope':slope,'intercept':my-slope*mx}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
