from src.stock_alert import needs_restock


def test_needs_restock():
    assert needs_restock(5, 5) is True
    assert needs_restock(2, 5) is True
    assert needs_restock(6, 5) is False
