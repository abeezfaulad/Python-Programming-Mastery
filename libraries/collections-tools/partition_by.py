"""partition by utility; Python 3.11+, standard library only."""

from __future__ import annotations


def partition_by(items: list, predicate):
    """Perform partition by with explicit validation where needed."""
    matched, unmatched = [], []
    for item in items:
        (matched if predicate(item) else unmatched).append(item)
    return matched, unmatched


if __name__ == "__main__":
    print(partition_by([1, 2, 3, 4], lambda n: n % 2 == 0))
