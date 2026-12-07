from datetime import datetime, timezone

from app.services.retention import is_expired


def test_policies_listed(client):
    r = client.get("/retention/policies")
    assert {p["channel"]: p["retention_days"] for p in r.json()}["voice"] == 365


def test_not_expired_inside_window():
    now = datetime(2024, 3, 10, tzinfo=timezone.utc)
    assert not is_expired("2024-03-01T00:00:00+00:00", 30, now)


def test_expired_after_window():
    now = datetime(2024, 5, 1, tzinfo=timezone.utc)
    assert is_expired("2024-03-01T00:00:00+00:00", 30, now)



def test_expired_endpoint(client):
    r = client.get("/retention/expired", params={"now": "2030-01-01T00:00:00+00:00"})
    body = r.json()
    assert 6 in body["message_ids"]   # 2020 email, past 2555 days
    assert 1 not in body["message_ids"]  # 2024 email, still inside


def test_expired_endpoint_needs_offset(client):
    r = client.get("/retention/expired", params={"now": "2030-01-01T00:00:00"})
    assert r.status_code == 422
