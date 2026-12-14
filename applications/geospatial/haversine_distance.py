"""Calculate great-circle distance between two latitude-longitude points in kilometres. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    a=data['start']; b=data['end']; rad=math.pi/180; p1,p2=float(a[0])*rad,float(b[0])*rad; dp=(float(b[0])-float(a[0]))*rad; dl=(float(b[1])-float(a[1]))*rad; h=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2; return 6371.0088*2*math.asin(math.sqrt(h))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
