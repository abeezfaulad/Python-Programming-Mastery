"""Compute accuracy, precision, recall, and F1 for binary labels. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    tp=sum(a==1 and p==1 for a,p in zip(data['actual'],data['predicted'])); tn=sum(a==0 and p==0 for a,p in zip(data['actual'],data['predicted'])); fp=sum(a==0 and p==1 for a,p in zip(data['actual'],data['predicted'])); fn=sum(a==1 and p==0 for a,p in zip(data['actual'],data['predicted'])); precision=tp/(tp+fp) if tp+fp else 0; recall=tp/(tp+fn) if tp+fn else 0; return {'accuracy':(tp+tn)/len(data['actual']) if data['actual'] else 0,'precision':precision,'recall':recall,'f1':2*precision*recall/(precision+recall) if precision+recall else 0}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
