"""Calculate the longest consecutive run of completed days.

Run this module directly to see a small example.
"""


def longest_streak(completed):
    best = current = 0
    for done in completed:
        current = current + 1 if done else 0
        best = max(best, current)
    return best


if __name__ == "__main__":
    print(longest_streak([True, True, False, True, True, True, False]))
