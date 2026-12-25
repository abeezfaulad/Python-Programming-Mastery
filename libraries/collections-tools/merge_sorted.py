"""merge sorted utility; Python 3.11+, standard library only."""

from __future__ import annotations


def merge_sorted(left: list, right: list):
    """Perform merge sorted with explicit validation where needed."""
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


if __name__ == "__main__":
    print(merge_sorted([1, 4, 7], [2, 3, 8]))
