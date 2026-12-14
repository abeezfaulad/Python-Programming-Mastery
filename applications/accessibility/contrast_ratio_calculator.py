"""Calculate WCAG relative luminance contrast ratio for two hex colors. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    lum=lambda s:sum(w*(int(s.lstrip('#')[i:i+2],16)/255/12.92 if int(s.lstrip('#')[i:i+2],16)/255<=0.04045 else ((int(s.lstrip('#')[i:i+2],16)/255+0.055)/1.055)**2.4) for i,w in zip((0,2,4),(0.2126,0.7152,0.0722))); a,b=sorted([lum(data['foreground']),lum(data['background'])],reverse=True); return (a+0.05)/(b+0.05)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
