"""flatten once utility; Python 3.11+, standard library only."""

from __future__ import annotations


def flatten_once(items: list):
    """Perform flatten once with explicit validation where needed."""
    return [value for group in items for value in group]


if __name__ == "__main__":
    print(flatten_once([[1, 2], [3], [4, 5]]))
