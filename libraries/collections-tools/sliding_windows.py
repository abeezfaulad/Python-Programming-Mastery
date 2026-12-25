"""sliding windows utility; Python 3.11+, standard library only."""

from __future__ import annotations


def sliding_windows(items: list, size: int):
    """Perform sliding windows with explicit validation where needed."""
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i : i + size] for i in range(max(0, len(items) - size + 1))]


if __name__ == "__main__":
    print(sliding_windows([1, 2, 3, 4], 3))
