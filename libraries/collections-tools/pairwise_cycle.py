"""pairwise cycle utility; Python 3.11+, standard library only."""

from __future__ import annotations


def pairwise_cycle(items: list):
    """Perform pairwise cycle with explicit validation where needed."""
    if len(items) < 2:
        return []
    return list(zip(items, items[1:] + items[:1]))


if __name__ == "__main__":
    print(pairwise_cycle(["a", "b", "c"]))
