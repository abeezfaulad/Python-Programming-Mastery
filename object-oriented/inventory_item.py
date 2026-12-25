"""Inventory item dataclass with validated stock operations."""

from dataclasses import dataclass


@dataclass
class InventoryItem:
    name: str
    unit_price: float
    quantity: int = 0

    def __post_init__(self) -> None:
        if not self.name.strip() or self.unit_price < 0 or self.quantity < 0:
            raise ValueError("Invalid item data.")

    @property
    def total_value(self) -> float:
        return self.unit_price * self.quantity

    def restock(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Restock amount must be positive.")
        self.quantity += amount
