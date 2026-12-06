from src.password_check import is_strong_password


def test_is_strong_password():
    assert is_strong_password("secret123") is True
    assert is_strong_password("onlyletters") is False
    assert is_strong_password("abc1") is False
