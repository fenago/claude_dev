"""gr-archive-api: a small message-archive service used for Claude Code labs.

Run it:   uvicorn app.main:app --reload
Docs:     http://127.0.0.1:8000/docs
"""
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

from app import db
from app.pagination import DEFAULT_PAGE_SIZE, MAX_PAGE_SIZE
from app.services import holds, retention, search

app = FastAPI(title="gr-archive-api", version="1.0.0")


class HoldRequest(BaseModel):
    custodian: str
    reason: str


@app.get("/search")
def search_route(
    q: str = Query(..., min_length=1, description="Text to find in subject or body"),
    channel: str | None = None,
    custodian: str | None = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(DEFAULT_PAGE_SIZE, ge=1, le=MAX_PAGE_SIZE),
):
    return search.search_messages(q, channel, custodian, page, page_size)


@app.get("/messages/{message_id}")
def get_message(message_id: int):
    message = db.fetch_one("SELECT * FROM messages WHERE id = ?", (message_id,))
    if message is None:
        raise HTTPException(status_code=404, detail="Not found")
    return message


@app.get("/retention/policies")
def retention_policies():
    return retention.list_policies()


@app.get("/retention/expired")
def retention_expired(now: datetime | None = None):
    """Message IDs past retention. `now` is for testing; defaults to the current time."""
    moment = now or datetime.now(timezone.utc)
    if moment.tzinfo is None:
        raise HTTPException(status_code=422, detail="now must include a UTC offset")
    ids = retention.expired_message_ids(moment)
    return {"as_of": moment.isoformat(), "count": len(ids), "message_ids": ids}


@app.post("/holds", status_code=201)
def create_hold(req: HoldRequest):
    try:
        return holds.place_hold(req.custodian, req.reason)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
