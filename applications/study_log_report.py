"""Aggregate study minutes by subject and calculate session averages.

Run this module directly to see a small example.
"""

from collections import defaultdict


def report(sessions):
    grouped = defaultdict(list)
    for subject, minutes in sessions:
        if minutes <= 0:
            raise ValueError("session minutes must be positive")
        grouped[subject].append(minutes)
    return {
        subject: {
            "sessions": len(values),
            "total_minutes": sum(values),
            "average_minutes": sum(values) / len(values),
        }
        for subject, values in sorted(grouped.items())
    }


if __name__ == "__main__":
    print(report([("Python", 45), ("Math", 30), ("Python", 60)]))
