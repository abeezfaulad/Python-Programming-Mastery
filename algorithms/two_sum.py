"""Find two indices whose values add to a target in one pass.

Run this module directly to see a small example.
"""


def find_pair(values, target):
    positions = {}
    for index, value in enumerate(values):
        needed = target - value
        if needed in positions:
            return positions[needed], index
        positions[value] = index
    return None


if __name__ == "__main__":
    print(find_pair([2, 7, 11, 15], 9))
