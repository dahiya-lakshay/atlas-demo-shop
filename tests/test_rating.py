from src.rating import average_rating


def test_average_rating():
    assert average_rating([4.0, 5.0]) == 4.5
    assert average_rating([5.0, 5.0, 5.0]) == 5.0
