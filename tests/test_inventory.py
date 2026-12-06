from src.inventory import is_in_stock


def test_is_in_stock():
    assert is_in_stock(5, 5) is True
    assert is_in_stock(10, 3) is True
    assert is_in_stock(2, 5) is False
