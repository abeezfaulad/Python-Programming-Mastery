"""Calculate a weighted average with input and zero-weight validation.

Run this module directly to see a small example.
"""


def weighted_average(values, weights):
    if not values or len(values) != len(weights):
        raise ValueError("values and weights must have equal non-zero length")
    total_weight = sum(weights)
    if total_weight == 0:
        raise ValueError("total weight cannot be zero")
    return sum(value * weight for value, weight in zip(values, weights)) / total_weight


if __name__ == "__main__":
    print(weighted_average([80, 90, 70], [2, 3, 1]))
