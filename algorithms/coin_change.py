"""Find the minimum number of coins needed to make an amount."""


def minimum_coins(coins, amount):
    """Return the minimum coin count, or None when the amount is impossible."""
    if not isinstance(amount, int) or isinstance(amount, bool) or amount < 0:
        raise ValueError("amount must be a non-negative integer")

    denominations = tuple(coins)
    if any(
        not isinstance(coin, int) or isinstance(coin, bool) or coin <= 0
        for coin in denominations
    ):
        raise ValueError("coins must contain positive integers")

    if amount == 0:
        return 0

    unreachable = amount + 1
    best = [0] + [unreachable] * amount
    for total in range(1, amount + 1):
        best[total] = min(
            (best[total - coin] + 1 for coin in denominations if coin <= total),
            default=unreachable,
        )

    return None if best[amount] == unreachable else best[amount]


if __name__ == "__main__":
    print(minimum_coins([1, 3, 4], 6))
