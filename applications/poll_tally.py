"""Tally poll votes and return all tied winners.

Run this module directly to see a small example.
"""

from collections import Counter


def tally(votes):
    counts = Counter(votes)
    if not counts:
        return {"counts": {}, "winners": []}
    highest = max(counts.values())
    winners = sorted(
        (choice for choice, count in counts.items() if count == highest), key=str
    )
    return {"counts": dict(counts), "winners": winners}


if __name__ == "__main__":
    print(tally(["Python", "Rust", "Python", "Go", "Rust"]))
