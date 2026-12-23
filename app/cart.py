"""Cart totals for Okala orders. Prices are in toman."""
import os

FREE_DELIVERY_FROM = 500_000
DELIVERY_FEE = 35_000


def subtotal(items: list[dict]) -> int:
    return sum(item["price"] * item["quantity"] for item in items)


def delivery_fee(amount: int) -> int:
    return 0 if amount >= FREE_DELIVERY_FROM else DELIVERY_FEE


def total(items: list[dict]) -> int:
    amount = subtotal(items)
    return amount + delivery_fee(amount)
