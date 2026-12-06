from src.email_mask import mask_email


def test_mask_email():
    assert mask_email("alice@example.com") == "a***@example.com"
    assert mask_email("bob@shop.io") == "b***@shop.io"
