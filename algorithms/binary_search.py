"""Return the index of target in a sorted list, or -1."""
def binary_search(values: list[int], target: int) -> int:
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target: return mid
        if values[mid] < target: low = mid + 1
        else: high = mid - 1
    return -1

if __name__ == "__main__": print(binary_search([2, 5, 8, 12, 16, 23, 38], 16))
