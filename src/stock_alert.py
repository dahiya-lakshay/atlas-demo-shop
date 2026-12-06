"""Warehouse low-stock alert helper."""


def needs_restock(current_qty: int, threshold: int) -> bool:
    """Return True if current_qty is at or below threshold."""
    # Bug: uses < instead of <=
    return current_qty < threshold
