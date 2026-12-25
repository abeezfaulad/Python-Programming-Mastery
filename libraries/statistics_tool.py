"""Reusable descriptive statistics using only the standard library."""

from statistics import mean, median, multimode, pstdev


def summarize(values: list[float]) -> dict[str, object]:
    if not values:
        raise ValueError("At least one value is required.")
    return {
        "count": len(values),
        "mean": mean(values),
        "median": median(values),
        "modes": multimode(values),
        "population_stddev": pstdev(values),
        "minimum": min(values),
        "maximum": max(values),
    }
