"""Find the maximum in every fixed-size window in linear time.

Run this module directly to see a small example.
"""

from collections import deque


def maxima(values, size):
    if not 0 < size <= len(values):
        raise ValueError("window size must be within the input length")
    candidates = deque()
    result = []
    for index, value in enumerate(values):
        while candidates and candidates[0] <= index - size:
            candidates.popleft()
        while candidates and values[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(index)
        if index >= size - 1:
            result.append(values[candidates[0]])
    return result


if __name__ == "__main__":
    print(maxima([1, 3, -1, -3, 5, 3, 6, 7], 3))
