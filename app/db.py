"""Database access for the archive service.

Uses SQLite from the Python standard library so the lab runs anywhere
with no extra services. The database path comes from GR_DB_PATH.
"""
import os
import sqlite3
from contextlib import contextmanager

DEFAULT_DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "archive.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY,
    channel TEXT NOT NULL,          -- email, chat, sms, voice
    sender TEXT NOT NULL,
    custodian TEXT NOT NULL,        -- the employee whose archive holds it
    subject TEXT NOT NULL,
    body TEXT NOT NULL,
    sent_at TEXT NOT NULL           -- ISO 8601 with a UTC offset
);
CREATE TABLE IF NOT EXISTS retention_policies (
    channel TEXT PRIMARY KEY,
    retention_days INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS legal_holds (
    id INTEGER PRIMARY KEY,
    custodian TEXT NOT NULL,
    reason TEXT NOT NULL,
    created_at TEXT NOT NULL,
    active INTEGER NOT NULL DEFAULT 1
);
"""


def db_path() -> str:
    return os.environ.get("GR_DB_PATH", DEFAULT_DB_PATH)


@contextmanager
def connect():
    conn = sqlite3.connect(db_path())
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)


def fetch_all(sql: str, params: tuple = ()) -> list[dict]:
    with connect() as conn:
        return [dict(row) for row in conn.execute(sql, params).fetchall()]


def fetch_one(sql: str, params: tuple = ()) -> dict | None:
    with connect() as conn:
        row = conn.execute(sql, params).fetchone()
        return dict(row) if row else None


def execute(sql: str, params: tuple = ()) -> int:
    """Run an INSERT/UPDATE and return the last row id."""
    with connect() as conn:
        cur = conn.execute(sql, params)
        return cur.lastrowid
