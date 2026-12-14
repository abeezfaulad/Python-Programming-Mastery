"""Calculate offset and page metadata for a paginated API. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    page=max(1,int(data['page'])); size=max(1,min(1000,int(data['page_size']))); total=max(0,int(data['total'])); return {'offset':(page-1)*size,'limit':size,'pages':math.ceil(total/size),'has_next':page*size<total}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
