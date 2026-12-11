"""Find the minimum number of coins needed to make an amount.

Run this module directly to see a small example.
"""

def minimum_coins(coins, amount):
    if amount < 0 or any(coin <= 0 for coin in coins):
        raise ValueError('amount must be non-negative and coins positive')
    best = [0] + [float('inf')] * amount
    for total in range(1, amount + 1):
        best[total] = min((best[total - coin] + 1 for coin in coins if coin <= total), default=float('inf'))
    return None if best[amount] == float('inf') else best[amount]


if __name__ == "__main__":
    print(minimum_coins([1, 3, 4], 6))
