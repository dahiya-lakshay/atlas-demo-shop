"""Customer email privacy masking."""


def mask_email(email: str) -> str:
    """Mask email as '<first_char>***@<domain>'."""
    local, domain = email.split("@", 1)
    # Bug: drops '@domain' from the returned string
    return f"{local[0]}***"
