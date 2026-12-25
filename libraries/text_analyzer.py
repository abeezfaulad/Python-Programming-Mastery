"""Analyze word and character counts in a text string."""

import re
from collections import Counter


def analyze(text: str) -> dict[str, object]:
    words = re.findall(r"\b[\w']+\b", text.lower())
    return {
        "characters": len(text),
        "words": len(words),
        "unique_words": len(set(words)),
        "top_words": Counter(words).most_common(10),
    }
