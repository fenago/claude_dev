def test_search_finds_subject_match(client):
    r = client.get("/search", params={"q": "quarterly"})
    assert r.status_code == 200
    assert [m["id"] for m in r.json()["results"]] == [1]


def test_search_finds_body_match(client):
    r = client.get("/search", params={"q": "compliance"})
    assert [m["id"] for m in r.json()["results"]] == [4]


def test_search_is_case_insensitive(client):
    r = client.get("/search", params={"q": "LUNCH"})
    assert r.json()["total"] == 1



def test_search_with_ampersand(client):
    r = client.get("/search", params={"q": "Q&A"})
    assert [m["id"] for m in r.json()["results"]] == [5]


def test_search_filters_by_channel(client):
    r = client.get("/search", params={"q": "release", "channel": "email"})
    assert r.json()["total"] == 0


def test_search_filters_by_custodian(client):
    r = client.get("/search", params={"q": "q&a", "custodian": "b.okafor"})
    assert r.json()["total"] == 1






def test_search_requires_query(client):
    r = client.get("/search")
    assert r.status_code == 422


def test_search_rejects_page_zero(client):
    r = client.get("/search", params={"q": "x", "page": 0})
    assert r.status_code == 422


def test_search_returns_results(client):
    # Weak test on purpose (Module 7 lab): what does this actually prove?
    r = client.get("/search", params={"q": "release"})
    assert isinstance(r.json()["results"], list)
