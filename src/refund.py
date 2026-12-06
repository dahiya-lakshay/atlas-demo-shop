"""Return and refund eligibility."""


def is_refundable(days_since_purchase: int) -> bool:
    """Items are refundable within 30 days inclusive (0 to 30)."""
    if days_since_purchase < 0:
        return False
    # Bug: uses < 30 instead of <= 30
    return days_since_purchase < 30
