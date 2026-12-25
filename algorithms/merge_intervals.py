"""Merge overlapping closed intervals.

Run this module directly to see a small example.
"""


def merge(intervals):
    result = []
    for start, end in sorted(intervals):
        if start > end:
            raise ValueError("interval start exceeds end")
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result


if __name__ == "__main__":
    print(merge([[1, 3], [2, 6], [8, 10], [9, 12]]))
