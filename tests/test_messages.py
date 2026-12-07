def test_get_message(client):
    r = client.get("/messages/1")
    assert r.status_code == 200
    assert r.json()["subject"] == "Quarterly review"


def test_get_message_keeps_offset(client):
    r = client.get("/messages/3")
    assert r.json()["sent_at"].endswith("-08:00")


def test_get_missing_message(client):
    r = client.get("/messages/9999")
    assert r.status_code == 404


def test_get_message_bad_id(client):
    r = client.get("/messages/abc")
    assert r.status_code == 422
