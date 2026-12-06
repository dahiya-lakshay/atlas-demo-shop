from src.shipping import calculate_shipping


def test_calculate_shipping():
    assert calculate_shipping(3.0) == 11.0
    assert calculate_shipping(1.0) == 7.0
