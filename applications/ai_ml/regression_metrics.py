"""Calculate MAE, MSE, RMSE, and R-squared. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    a=list(map(float,data['actual'])); p=list(map(float,data['predicted'])); errors=[x-y for x,y in zip(a,p)]; mean=statistics.mean(a) if a else 0; return {'mae':statistics.mean(abs(x) for x in errors) if errors else 0,'mse':statistics.mean(x*x for x in errors) if errors else 0,'rmse':math.sqrt(statistics.mean(x*x for x in errors)) if errors else 0,'r2':1-sum(x*x for x in errors)/sum((x-mean)**2 for x in a) if len(a)>1 and sum((x-mean)**2 for x in a) else None}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
