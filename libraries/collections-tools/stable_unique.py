"""stable unique utility; Python 3.11+, standard library only."""

from __future__ import annotations


def stable_unique(items: list):
    """Perform stable unique with explicit validation where needed."""
    seen, result = set(), []
    for item in items:
        marker = repr(item)
        if marker not in seen:
            seen.add(marker)
            result.append(item)
    return result


if __name__ == "__main__":
    print(stable_unique([3, 1, 3, 2, 1]))
