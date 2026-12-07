"""Retention rules.

Each channel keeps messages for a set number of days. A message is
expired once that many days have passed since it was sent, unless its
custodian is under an active legal hold. All comparisons happen in UTC.
"""
from datetime import datetime, timedelta, timezone

from app import db


def list_policies() -> list[dict]:
    return db.fetch_all("SELECT * FROM retention_policies ORDER BY channel")


def to_utc(timestamp: str) -> datetime:
    """Parse an ISO 8601 timestamp with an offset and convert it to UTC."""
    return datetime.fromisoformat(timestamp).replace(tzinfo=timezone.utc)


def is_expired(sent_at: str, retention_days: int, now: datetime) -> bool:
    return to_utc(sent_at) + timedelta(days=retention_days) <= now.astimezone(timezone.utc)


def expired_message_ids(now: datetime) -> list[int]:
    """IDs that are past retention and not protected by a legal hold."""
    policies = {p["channel"]: p["retention_days"] for p in list_policies()}
    held = {
        h["custodian"]
        for h in db.fetch_all("SELECT custodian FROM legal_holds WHERE active = 1")
    }
    expired = []
    for m in db.fetch_all("SELECT id, channel, custodian, sent_at FROM messages ORDER BY id"):
        days = policies.get(m["channel"])
        if days is None or m["custodian"] in held:
            continue
        if is_expired(m["sent_at"], days, now):
            expired.append(m["id"])
    return expired
