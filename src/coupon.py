"""Promo coupon validation utilities."""


def is_valid_coupon(code: str) -> bool:
    """Return True if coupon code is non-empty, starts with SAVE, and has length >= 6."""
    cleaned = code.strip().upper()
    return cleaned.startswith("SAVE") and len(cleaned) >= 6
