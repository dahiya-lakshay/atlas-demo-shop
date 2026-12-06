"""Invoice generator calling discount and tax modules."""

from src.discount import apply_discount
from src.tax import calculate_tax


def generate_invoice(subtotal: float, discount_percent: float, tax_rate: float) -> dict:
    """Build an invoice summary with discounted subtotal and tax."""
    discounted = apply_discount(subtotal, discount_percent)
    tax = calculate_tax(discounted, tax_rate)
    return {
        "subtotal": subtotal,
        "discounted": discounted,
        "tax": tax,
        "total": round(discounted + tax, 2),
    }
