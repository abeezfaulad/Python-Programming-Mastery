"""Calculate attendance percentage and classes needed to reach a target.

Run this module directly to see a small example.
"""

import math


def attendance_report(attended, conducted, target=75):
    if conducted < 0 or not 0 <= attended <= conducted or not 0 < target <= 100:
        raise ValueError("invalid attendance inputs")
    percentage = 100 * attended / conducted if conducted else 0.0
    if target == 100:
        needed = 0 if attended == conducted else None
    else:
        needed = max(
            0, math.ceil((target * conducted - 100 * attended) / (100 - target))
        )
    return {"percentage": round(percentage, 2), "classes_to_attend": needed}


if __name__ == "__main__":
    print(attendance_report(42, 50, 75))
