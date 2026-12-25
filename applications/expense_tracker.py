"""Collect expenses and summarize totals by category."""

from collections import defaultdict


def main() -> None:
    totals: defaultdict[str, float] = defaultdict(float)
    while True:
        category = input("Category (or done): ").strip()
        if category.lower() == "done":
            break
        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("Enter a valid amount.")
            continue
        if not category or amount <= 0:
            print("Enter a category and positive amount.")
            continue
        totals[category] += amount
    for category, amount in sorted(totals.items()):
        print(f"{category}: {amount:.2f}")
    print(f"Total: {sum(totals.values()):.2f}")


if __name__ == "__main__":
    main()
