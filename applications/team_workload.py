"""Aggregate hours per team member and flag overloaded workloads.

Run this module directly to see a small example.
"""

from collections import defaultdict


def workload(assignments, limit):
    if limit < 0 or any(hours < 0 for _, hours in assignments):
        raise ValueError("hours and limit cannot be negative")
    totals = defaultdict(float)
    for person, hours in assignments:
        totals[person] += hours
    return {
        person: {"hours": hours, "overloaded": hours > limit}
        for person, hours in sorted(totals.items())
    }


if __name__ == "__main__":
    print(workload([("Asha", 4), ("Ben", 6), ("Asha", 5)], 8))
