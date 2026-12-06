from src.loyalty import calculate_points


def test_calculate_points():
    assert calculate_points(100.0) == 10
    assert calculate_points(55.0) == 5
