"""Calculate bounded exponential retry delays without sleeping."""


def retry_delays(
    attempts: int, base_seconds: float = 1.0, cap_seconds: float = 60.0
) -> list[float]:
    """Return one delay per retry, doubling each time up to cap_seconds."""
    if attempts < 0 or base_seconds < 0 or cap_seconds < 0:
        raise ValueError("attempts and delay values must be non-negative")
    return [min(base_seconds * (2**index), cap_seconds) for index in range(attempts)]


if __name__ == "__main__":
    print(retry_delays(5, 0.5, 4))
