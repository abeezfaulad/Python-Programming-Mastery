def run(first: tuple[float, float], second: tuple[float, float]) -> float:
    """Return overlap length for two half-open numeric intervals."""
    if first[1] < first[0] or second[1] < second[0]:
        raise ValueError("reversed interval")
    return max(0.0, min(first[1], second[1]) - max(first[0], second[0]))
