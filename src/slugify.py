"""URL slug formatting utilities."""


def make_slug(title: str) -> str:
    """Convert a product title into a lowercase hyphenated URL slug."""
    # Bug: joins with underscores instead of hyphens
    return "_".join(title.strip().lower().split())
