from src.currency import usd_to_cents


def test_usd_to_cents():
    assert usd_to_cents(12.34) == 1234
    assert usd_to_cents(5.0) == 500
