"""Message search.

Searches subject and body for a plain-text query, newest first, one page
at a time. The query is matched literally (case-insensitive), never as a
pattern, so characters like + * ( ) are safe.
"""
from app import db
from app.pagination import DEFAULT_PAGE_SIZE, page_offset


def search_messages(
    query: str,
    channel: str | None = None,
    custodian: str | None = None,
    page: int = 1,
    page_size: int = DEFAULT_PAGE_SIZE,
) -> dict:
    needle = query.lower()
    sql = "SELECT * FROM messages WHERE 1=1"
    params: list = []
    if channel:
        sql += " AND channel = ?"
        params.append(channel)
    if custodian:
        sql += " AND custodian = ?"
        params.append(custodian)
    sql += " ORDER BY sent_at DESC, id DESC"

    rows = db.fetch_all(sql, tuple(params))
    matches = [
        r for r in rows
        if needle in r["subject"].lower() or needle in r["body"].lower()
    ]

    start = page_offset(page, page_size)
    return {
        "query": query,
        "page": page,
        "page_size": page_size,
        "total": len(matches),
        "results": matches[start:start + page_size],
    }
