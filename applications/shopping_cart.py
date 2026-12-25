"""Calculate a cart total with per-line discounts and tax.

Run this module directly to see a small example.
"""


def cart_total(items, tax_rate=0):
    if not 0 <= tax_rate <= 1:
        raise ValueError("tax rate must be between 0 and 1")
    subtotal = 0.0
    for item in items:
        price = item["price"]
        quantity = item["quantity"]
        discount = item.get("discount", 0)
        if price < 0 or quantity < 0 or not 0 <= discount <= 1:
            raise ValueError("invalid cart line")
        subtotal += price * quantity * (1 - discount)
    return round(subtotal * (1 + tax_rate), 2)


if __name__ == "__main__":
    print(
        cart_total(
            [
                {"price": 100, "quantity": 2, "discount": 0.1},
                {"price": 50, "quantity": 1},
            ],
            0.18,
        )
    )
