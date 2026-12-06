"""Account password strength validation."""


def is_strong_password(password: str) -> bool:
    """Return True if password has at least 8 characters AND contains a digit."""
    # Bug: uses 'or' instead of 'and'
    return len(password) >= 8 or any(ch.isdigit() for ch in password)
