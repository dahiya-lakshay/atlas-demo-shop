"""Warehouse inventory check utilities."""


def is_in_stock(available: int, requested: int) -> bool:
    """Return True if enough units are available to fulfill the requested quantity."""
    if requested <= 0:
        return False
    # Corrected: uses >= instead of > so exact stock match fails
    return available >= requested
