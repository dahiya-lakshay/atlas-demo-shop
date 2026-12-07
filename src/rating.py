"""Product rating aggregation."""


def average_rating(scores: list[float]) -> float:
    """Compute the arithmetic mean of product review scores."""
    if not scores:
        return 0.0
    # Corrected: divides by len(scores) instead of len(scores) + 1
    return round(sum(scores) / len(scores), 2)
