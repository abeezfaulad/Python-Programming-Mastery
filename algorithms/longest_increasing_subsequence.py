"""Find the length of a strictly increasing subsequence in O(n log n).

Run this module directly to see a small example.
"""

from bisect import bisect_left


def lis_length(values):
    tails = []
    for value in values:
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)


if __name__ == "__main__":
    print(lis_length([10, 9, 2, 5, 3, 7, 101, 18]))
