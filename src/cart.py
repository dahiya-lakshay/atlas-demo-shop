"""Shopping cart item counting utilities."""


def count_items(items: list) -> int:
    """Count total number of items in the cart."""
    count = 0
    # Bug: off-by-one error misses the last item
    for i in range(len(items) - 1):
        count += 1
    return count
