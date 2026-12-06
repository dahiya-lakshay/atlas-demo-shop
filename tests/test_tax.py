from src.tax import calculate_tax


def test_calculate_tax():
    assert calculate_tax(100.0, 0.1) == 10.0
    assert calculate_tax(200.0, 0.05) == 10.0
