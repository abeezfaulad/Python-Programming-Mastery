"""Fit a simple least-squares line and return its slope and intercept.

Run this module directly to see a small example.
"""


def fit_line(xs, ys):
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("equal samples with at least two values are required")
    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)
    variance = sum((x - mean_x) ** 2 for x in xs)
    if variance == 0:
        raise ValueError("x values must vary")
    slope = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys)) / variance
    return {"slope": slope, "intercept": mean_y - slope * mean_x}


if __name__ == "__main__":
    print(fit_line([1, 2, 3, 4], [2, 3, 5, 4]))
