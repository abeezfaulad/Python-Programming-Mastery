def run(limit: int) -> list[int]:
    """Return all primes less than or equal to limit."""
    if limit < 0:
        raise ValueError("limit must be non-negative")
    flags = bytearray(b"\x01") * (limit + 1)
    if limit >= 0:
        flags[0] = 0
    if limit >= 1:
        flags[1] = 0
    for p in range(2, int(limit**0.5) + 1):
        if flags[p]:
            flags[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [i for i, flag in enumerate(flags) if flag]
