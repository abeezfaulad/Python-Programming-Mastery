"""chunked utility; Python 3.11+, standard library only."""

from __future__ import annotations


def chunked(items: list, size: int):
    """Perform chunked with explicit validation where needed."""
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[index : index + size] for index in range(0, len(items), size)]


if __name__ == "__main__":
    print(chunked([1, 2, 3, 4, 5], 2))
