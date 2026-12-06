from src.refund import is_refundable


def test_is_refundable():
    assert is_refundable(30) is True
    assert is_refundable(15) is True
    assert is_refundable(31) is False
