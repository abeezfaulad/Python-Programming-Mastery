"""Return the index of a target in a sorted list, or -1 if absent."""


def binary_search(values: list[int], target: int) -> int:
    """Find target in ascending values using binary search."""
    low, high = 0, len(values) - 1

    while low <= high:
        middle = (low + high) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1


if __name__ == "__main__":
    sample = [2, 5, 8, 12, 16, 23, 38]
    print(binary_search(sample, 16))
