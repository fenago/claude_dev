"""Page/offset helpers shared by list endpoints."""

DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100


def page_offset(page: int, page_size: int) -> int:
    """Return the row offset for a 1-based page number."""
    return (page - 1) * page_size
