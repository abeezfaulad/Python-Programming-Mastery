"""Calculate Pearson correlation for paired numeric observations.

Run this module directly to see a small example.
"""

from math import sqrt


def correlation(xs, ys):
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("equal samples with at least two values are required")
    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)
    numerator = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    spread_x = sum((x - mean_x) ** 2 for x in xs)
    spread_y = sum((y - mean_y) ** 2 for y in ys)
    if spread_x == 0 or spread_y == 0:
        raise ValueError("correlation is undefined for constant input")
    return numerator / sqrt(spread_x * spread_y)


if __name__ == "__main__":
    print(correlation([1, 2, 3, 4], [2, 4, 5, 8]))
