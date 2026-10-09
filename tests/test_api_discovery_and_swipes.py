"""Tests for Discovery and Swipe API endpoints."""

from starlette.testclient import TestClient


def test_discovery_feed(client: TestClient):
    """GET /api/discovery/feed returns candidate cards with distance and compatibility."""
    res = client.get("/api/discovery/feed?user_id=1&max_distance_km=1000")
    assert res.status_code == 200
    candidates = res.json()
    assert len(candidates) >= 1

    cand = candidates[0]
    assert "distance_km" in cand
    assert "compatibility_score" in cand
    assert "mutual_interests" in cand
    assert "profile" in cand
    assert cand["profile"]["id"] != 1


def test_swipe_flow_and_matches(client: TestClient):
    """POST /api/discovery/swipe handles swipes and detects matches."""
    # User 1 likes User 2
    res1 = client.post(
        "/api/discovery/swipe",
        json={"from_user_id": 1, "to_user_id": 2, "action": "like"},
    )
    assert res1.status_code == 200
    assert res1.json()["is_match"] is False

    # User 2 likes User 1 -> Mutual match
    res2 = client.post(
        "/api/discovery/swipe",
        json={"from_user_id": 2, "to_user_id": 1, "action": "like"},
    )
    assert res2.status_code == 200
    data2 = res2.json()
    assert data2["is_match"] is True
    assert data2["matched_profile"]["id"] == 1

    # Check match in list
    match_res = client.get("/api/matches?user_id=1")
    assert match_res.status_code == 200
    assert any(m["id"] == 2 for m in match_res.json())


def test_cannot_swipe_on_self(client: TestClient):
    """Swiping on oneself returns 400 Bad Request."""
    res = client.post(
        "/api/discovery/swipe",
        json={"from_user_id": 1, "to_user_id": 1, "action": "like"},
    )
    assert res.status_code == 400
    assert "self" in res.json()["detail"].lower()
