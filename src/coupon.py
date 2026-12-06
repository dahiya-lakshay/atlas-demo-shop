"""Promo coupon validation utilities."""


def is_valid_coupon(code: str) -> bool:
    """Return True if coupon code is non-empty, starts with SAVE, and has length >= 6."""
    cleaned = code.strip().upper()
    # Bug: wrong minimum length check (> 8 instead of >= 6)
    return cleaned.startswith("SAVE") and len(cleaned) > 8
