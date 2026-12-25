"""rotate sequence utility; Python 3.11+, standard library only."""

from __future__ import annotations


def rotate_sequence(items: list, steps: int):
    """Perform rotate sequence with explicit validation where needed."""
    if not items:
        return []
    offset = steps % len(items)
    return items[-offset:] + items[:-offset] if offset else items.copy()


if __name__ == "__main__":
    print(rotate_sequence([1, 2, 3, 4], 1))
