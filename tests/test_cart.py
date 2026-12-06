from src.cart import count_items


def test_count_items():
    assert count_items([1, 2, 3]) == 3
    assert count_items(["a"]) == 1
