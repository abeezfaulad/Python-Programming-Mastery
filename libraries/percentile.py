"""Estimate a percentile using linear interpolation between sorted observations.

Run this module directly to see a small example.
"""


def percentile(values, percent):
    if not values or not 0 <= percent <= 100:
        raise ValueError("values must be non-empty and percent must be 0..100")
    ordered = sorted(values)
    position = (len(ordered) - 1) * percent / 100
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    return ordered[lower] + (ordered[upper] - ordered[lower]) * (position - lower)


if __name__ == "__main__":
    print(percentile([10, 20, 30, 40], 75))
