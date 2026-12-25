"""Calculate completion percentage and remaining amount for a weekly goal.

Run this module directly to see a small example.
"""


def goal_status(target, actual):
    if target <= 0 or actual < 0:
        raise ValueError("target must be positive and actual non-negative")
    return {
        "complete": actual >= target,
        "percentage": round(actual / target * 100, 1),
        "remaining": max(0, target - actual),
    }


if __name__ == "__main__":
    print(goal_status(10, 7))
