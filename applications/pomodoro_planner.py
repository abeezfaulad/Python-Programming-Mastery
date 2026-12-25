"""Generate focus and break intervals for a Pomodoro session.

Run this module directly to see a small example.
"""


def schedule(cycles=4, focus=25, short_break=5, long_break=15):
    if cycles <= 0 or min(focus, short_break, long_break) <= 0:
        raise ValueError("cycles and durations must be positive")
    result = []
    for cycle in range(1, cycles + 1):
        result.append(("focus", focus))
        if cycle < cycles:
            is_long = cycle % 4 == 0
            result.append(
                (
                    "long break" if is_long else "short break",
                    long_break if is_long else short_break,
                )
            )
    return result


if __name__ == "__main__":
    print(schedule(4, 25, 5, 15))
