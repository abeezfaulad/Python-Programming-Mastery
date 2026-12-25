"""histogram bins utility; Python 3.11+, standard library only."""

from __future__ import annotations


def histogram_bins(values: list[float], width: float):
    """Perform histogram bins with explicit validation where needed."""
    if not values:
        raise ValueError("values must not be empty")
    if width <= 0:
        raise ValueError("width must be positive")
    origin = min(values)
    counts: dict[int, int] = {}
    for value in values:
        index = int((value - origin) // width)
        counts[index] = counts.get(index, 0) + 1
    return {
        f"[{origin + i * width:g}, {origin + (i + 1) * width:g})": counts[i]
        for i in sorted(counts)
    }


if __name__ == "__main__":
    print(histogram_bins([1, 1.2, 2.1, 3.4], 1))
