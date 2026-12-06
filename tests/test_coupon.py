from src.coupon import is_valid_coupon


def test_is_valid_coupon():
    assert is_valid_coupon("SAVE20") is True
    assert is_valid_coupon("save100") is True
    assert is_valid_coupon("SAVE1") is False
