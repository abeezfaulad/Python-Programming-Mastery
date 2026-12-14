"""mechanical engineering text signal report: extract token frequencies and keyword coverage from text.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "mechanical_engineering"
PROJECT = "text_signal_report"


def run(data: dict) -> dict:
    """Run the mechanical engineering text signal report analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    text_value = str(data.get("text", ""))
        tokens = re.findall(r"[\w'-]+", text_value.casefold())
        keywords = [str(x).casefold() for x in data.get("keywords", [])]
        counts = Counter(tokens)
        result = {"token_count": len(tokens), "unique_tokens": len(counts), "top_tokens": counts.most_common(10), "keyword_hits": {word: counts[word] for word in keywords}}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
