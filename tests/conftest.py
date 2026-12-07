"""Test fixtures: every test gets its own small, known database."""
import pytest
from fastapi.testclient import TestClient

from app import db

MESSAGES = [
    # id, channel, sender, custodian, subject, body, sent_at
    (1, "email", "a.patel", "a.patel", "Quarterly review", "Numbers attached.", "2024-03-01T09:00:00+00:00"),
    (2, "chat", "b.okafor", "b.okafor", "C++ build failure", "Fails on new flags.", "2024-03-02T10:00:00-05:00"),
    (3, "sms", "c.nguyen", "c.nguyen", "Lunch plans", "Noon?", "2024-03-03T11:00:00-08:00"),
    (4, "voice", "d.moreau", "d.moreau", "Escalation", "Escalating to compliance.", "2024-03-04T12:00:00-04:00"),
    (5, "email", "a.patel", "b.okafor", "Q&A follow-up", "Town hall Q&A notes.", "2024-03-05T13:00:00+00:00"),
    (6, "email", "e.silva", "e.silva", "Trade confirmation", "Confirm the trade.", "2020-01-01T20:00:00-08:00"),
]
for n in range(7, 32):  # 25 more messages so paging has something to page through
    MESSAGES.append((n, "chat", "f.kowalski", "f.kowalski", "Release schedule",
                     f"Release note {n}.", f"2024-04-{n - 6:02d}T08:00:00+00:00"))

POLICIES = [("email", 2555), ("chat", 1095), ("sms", 1095), ("voice", 365)]


@pytest.fixture()
def client(tmp_path, monkeypatch):
    path = str(tmp_path / "test.db")
    monkeypatch.setenv("GR_DB_PATH", path)
    with db.connect() as conn:
        db.init_schema(conn)
        conn.executemany("INSERT INTO messages VALUES (?, ?, ?, ?, ?, ?, ?)", MESSAGES)
        conn.executemany("INSERT INTO retention_policies VALUES (?, ?)", POLICIES)
    from app.main import app
    return TestClient(app)
