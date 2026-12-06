"""Shipping fee calculation utilities."""


def calculate_shipping(weight_kg: float) -> float:
    """Calculate shipping cost: base $5.00 plus $2.00 per kg."""
    if weight_kg <= 0:
        raise ValueError("Weight must be positive")
    base_fee = 5.0
    # Bug: subtracts weight charge instead of adding it
    return base_fee - (weight_kg * 2.0)
