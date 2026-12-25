"""Identify products at or below their reorder thresholds.

Run this module directly to see a small example.
"""


def needs_reorder(inventory):
    return sorted(
        (item for item in inventory if item["stock"] <= item["reorder_level"]),
        key=lambda item: item["name"].casefold(),
    )


if __name__ == "__main__":
    print(
        needs_reorder(
            [
                {"name": "Pen", "stock": 12, "reorder_level": 20},
                {"name": "Book", "stock": 30, "reorder_level": 10},
            ]
        )
    )
