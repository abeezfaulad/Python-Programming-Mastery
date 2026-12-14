"""Build a safe SQL WHERE clause using placeholders and separate values. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    allowed=set(data['allowed_columns']); clauses=[]; values=[]
    for key,value in data['filters'].items():
        if key not in allowed or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*',key): raise ValueError('unapproved filter column')
        clauses.append(f'"{key}" = ?'); values.append(value)
    return {'where':' AND '.join(clauses) if clauses else '1=1','parameters':values}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
