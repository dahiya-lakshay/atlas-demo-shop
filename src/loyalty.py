"""Loyalty points calculation."""


def calculate_points(amount: float) -> int:
    """Award 1 loyalty point for every $10 spent (rounded down)."""
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    # Bug: divides by 100 instead of 10
    return int(amount // 100)
