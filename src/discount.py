"""Discount calculation utilities."""


def apply_discount(price: float, percent: float) -> float:
    """Return the final price after subtracting the percentage discount."""
    if percent < 0 or percent > 100:
        raise ValueError("Discount percent must be between 0 and 100")
    # Bug: adds discount instead of subtracting it
    return price + (price * percent / 100.0)
