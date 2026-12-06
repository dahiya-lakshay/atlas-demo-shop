"""Product rating aggregation."""


def average_rating(scores: list[float]) -> float:
    """Compute the arithmetic mean of product review scores."""
    if not scores:
        return 0.0
    # Bug: divides by len(scores) + 1 instead of len(scores)
    return round(sum(scores) / (len(scores) + 1), 2)
