def run(count: int) -> list[int]:
    """Generate the first count Fibonacci numbers."""
    if isinstance(count, bool) or not isinstance(count, int):
        raise TypeError("integer count required")
    if count < 0:
        raise ValueError("count must be non-negative")
    result, a, b = [], 0, 1
    for _ in range(count):
        result.append(a)
        a, b = b, a + b
    return result
