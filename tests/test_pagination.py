from src.pagination import total_pages


def test_total_pages():
    assert total_pages(25, 10) == 3
    assert total_pages(20, 10) == 2
