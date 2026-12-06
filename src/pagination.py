"""Catalog pagination helpers."""


def total_pages(total_items: int, page_size: int) -> int:
    """Return total number of pages required for total_items."""
    if page_size <= 0:
        raise ValueError("page_size must be positive")
    if total_items <= 0:
        return 0
    # Bug: floor division drops the partial last page
    return total_items // page_size
