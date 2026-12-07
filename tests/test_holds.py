def test_place_hold(client):
    r = client.post("/holds", json={"custodian": "e.silva", "reason": "Case 2024-17"})
    assert r.status_code == 201
    assert r.json()["active"] is True


def test_hold_requires_reason(client):
    r = client.post("/holds", json={"custodian": "e.silva", "reason": " "})
    assert r.status_code == 422


def test_hold_requires_custodian(client):
    r = client.post("/holds", json={"custodian": "", "reason": "Case 2024-17"})
    assert r.status_code == 422


def test_hold_protects_messages_from_expiry(client):
    now = {"now": "2030-01-01T00:00:00+00:00"}
    before = client.get("/retention/expired", params=now).json()["message_ids"]
    assert 6 in before
    client.post("/holds", json={"custodian": "e.silva", "reason": "Case 2024-17"})
    after = client.get("/retention/expired", params=now).json()["message_ids"]
    assert 6 not in after
