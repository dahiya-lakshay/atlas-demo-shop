from src.slugify import make_slug


def test_make_slug():
    assert make_slug("Running Shoes") == "running-shoes"
    assert make_slug("  Wireless   Mouse ") == "wireless-mouse"
