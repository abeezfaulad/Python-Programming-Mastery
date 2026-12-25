"""Find unfinished assignments whose due date has passed.

Run this module directly to see a small example.
"""

from datetime import date


def overdue(assignments, today=None):
    today = today or date.today()
    return [item for item in assignments if not item["done"] and item["due"] < today]


if __name__ == "__main__":
    print(
        overdue(
            [{"title": "Lab report", "due": date(2026, 12, 10), "done": False}],
            date(2026, 12, 11),
        )
    )
