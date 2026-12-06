"""Sales tax calculation utilities."""


def calculate_tax(amount: float, rate: float) -> float:
    """Return the tax amount for a given subtotal and tax rate (e.g. 0.1 for 10%)."""
    if amount < 0 or rate < 0:
        raise ValueError("Amount and rate must be non-negative")
    # Bug: subtracts amount instead of returning amount * rate
    return amount - (amount * rate)
