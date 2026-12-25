"""Settle shared expenses with a greedy debtor-creditor matching strategy.

Run this module directly to see a small example.
"""


def settle(balances):
    if round(sum(balances.values()), 2) != 0:
        raise ValueError("balances must sum to zero")
    debtors = [[name, -amount] for name, amount in balances.items() if amount < 0]
    creditors = [[name, amount] for name, amount in balances.items() if amount > 0]
    transfers = []
    left = right = 0
    while left < len(debtors) and right < len(creditors):
        amount = min(debtors[left][1], creditors[right][1])
        transfers.append((debtors[left][0], creditors[right][0], round(amount, 2)))
        debtors[left][1] -= amount
        creditors[right][1] -= amount
        if debtors[left][1] == 0:
            left += 1
        if creditors[right][1] == 0:
            right += 1
    return transfers


if __name__ == "__main__":
    print(settle({"Asha": -50, "Ben": 20, "Chen": 30}))
