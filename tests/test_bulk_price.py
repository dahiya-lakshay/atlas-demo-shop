from src.bulk_price import bulk_total


def test_bulk_total():
    assert bulk_total(10.0, 10) == 90.0
    assert bulk_total(10.0, 5) == 50.0
