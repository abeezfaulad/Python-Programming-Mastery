def run(text: str) -> dict[str, int]:
    """Count Unicode words, ordered by frequency then alphabetically."""
    import re
    from collections import Counter

    counts = Counter(re.findall(r"[^\W_]+", text.casefold(), re.UNICODE))
    return dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))
