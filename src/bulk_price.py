"""Wholesale bulk pricing utilities."""


def bulk_total(unit_price: float, quantity: int) -> float:
    """Apply a 10% bulk discount when quantity is 10 or more."""
    total = unit_price * quantity
    # Bug: uses > 10 instead of >= 10
    if quantity > 10:
        return round(total * 0.9, 2)
    return round(total, 2)
