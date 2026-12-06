"""Currency conversion utilities."""


def usd_to_cents(dollars: float) -> int:
    """Convert a USD dollar amount to integer cents."""
    # Bug: multiplies by 10 instead of 100
    return round(dollars * 10)
