"""Create data/archive.db with about 500 fake archived messages.

Run:  python -m data.seed

Everything here is invented. No real people, companies or messages.
The random seed is fixed, so every developer gets the same database.
"""
import os
import random
from datetime import datetime, timedelta, timezone

from app import db

CUSTODIANS = [
    "a.patel", "b.okafor", "c.nguyen", "d.moreau", "e.silva",
    "f.kowalski", "g.haddad", "h.tanaka", "i.oconnor", "j.mensah",
]
CHANNELS = ["email", "chat", "sms", "voice"]
OFFSETS = {  # office time zones, so timestamps carry real offsets
    "Vancouver": -8, "Halifax": -4, "London": 0, "New York": -5,
}
TOPICS = [
    ("Quarterly review", "Numbers for the quarterly review are attached."),
    ("Client onboarding", "The onboarding checklist for the new client is ready."),
    ("Trade confirmation", "Please confirm the trade details before end of day."),
    ("Policy update", "The updated communications policy takes effect next month."),
    ("Meeting notes", "Notes from this morning's meeting are below."),
    ("Escalation", "Escalating this ticket to the compliance team."),
    ("Lunch plans", "Anyone up for lunch at noon?"),
    ("Release schedule", "The release moves to Thursday after QA sign-off."),
    ("C++ build failure", "The C++ build fails on the new compiler flags."),
    ("Q&A follow-up", "Following up on the Q&A from the town hall."),
]
POLICIES = {"email": 2555, "chat": 1095, "sms": 1095, "voice": 365}


def build(path: str, count: int = 500, rng_seed: int = 42) -> None:
    rng = random.Random(rng_seed)
    if os.path.exists(path):
        os.remove(path)
    os.environ["GR_DB_PATH"] = path
    with db.connect() as conn:
        db.init_schema(conn)
        for channel, days in POLICIES.items():
            conn.execute(
                "INSERT INTO retention_policies (channel, retention_days) VALUES (?, ?)",
                (channel, days),
            )
        start = datetime(2022, 1, 3, tzinfo=timezone.utc)
        for i in range(1, count + 1):
            custodian = rng.choice(CUSTODIANS)
            sender = rng.choice(CUSTODIANS)
            channel = rng.choice(CHANNELS)
            subject, body = rng.choice(TOPICS)
            office = rng.choice(list(OFFSETS))
            tz = timezone(timedelta(hours=OFFSETS[office]))
            moment = start + timedelta(minutes=rng.randint(0, 60 * 24 * 1400))
            conn.execute(
                "INSERT INTO messages (id, channel, sender, custodian, subject, body, sent_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (i, channel, sender, custodian, subject,
                 f"{body} (ref #{i}, {office} office)", moment.astimezone(tz).isoformat()),
            )


if __name__ == "__main__":
    target = db.DEFAULT_DB_PATH
    build(os.path.abspath(target))
    print(f"Seeded {os.path.abspath(target)}")
