"""Shopping cart item counting utilities."""


def count_items(items: list) -> int:
    """Count total number of items in the cart."""
    count = 0
    # Corrected: range(len(items)) includes the last item
    for i in range(len(items)):
        count += 1
    return count
