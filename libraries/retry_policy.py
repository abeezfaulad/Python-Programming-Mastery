"""Generate capped exponential retry delays with validated settings.

Run this module directly to see a small example.
"""

def retry_delays(attempts, base=1.0, cap=60.0):
    if attempts < 0 or base < 0 or cap < 0:
        raise ValueError('retry settings cannot be negative')
    return [min(cap, base * (2 ** index)) for index in range(attempts)]


if __name__ == "__main__":
    print(retry_delays(6, base=1, cap=30))
