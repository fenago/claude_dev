"""Legal holds: a hold on a custodian stops their messages from expiring."""
from datetime import datetime, timezone

from app import db


def place_hold(custodian: str, reason: str) -> dict:
    if not custodian.strip():
        raise ValueError("custodian is required")
    if not reason.strip():
        raise ValueError("reason is required")
    created_at = datetime.now(timezone.utc).isoformat()
    hold_id = db.execute(
        "INSERT INTO legal_holds (custodian, reason, created_at, active) VALUES (?, ?, ?, 1)",
        (custodian, reason, created_at),
    )
    return {"id": hold_id, "custodian": custodian, "reason": reason,
            "created_at": created_at, "active": True}


def is_on_hold(custodian: str) -> bool:
    row = db.fetch_one(
        "SELECT 1 FROM legal_holds WHERE custodian = ? AND active = 1", (custodian,)
    )
    return row is not None
