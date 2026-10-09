"""Tests for Messages and Stories API endpoints."""

from starlette.testclient import TestClient


def test_messaging_api(client: TestClient):
    """POST /api/messages sends chat messages, GET /conversation retrieves history."""
    msg_res = client.post(
        "/api/messages",
        json={"sender_id": 1, "receiver_id": 2, "content": "Keling, uchrashamiz!", "msg_type": "text"},
    )
    assert msg_res.status_code == 201
    msg_data = msg_res.json()
    assert msg_data["content"] == "Keling, uchrashamiz!"
    assert msg_data["is_read"] is False

    # Get conversation
    convo_res = client.get("/api/messages/conversation?user_id=1&partner_id=2")
    assert convo_res.status_code == 200
    convo = convo_res.json()
    assert len(convo) >= 1
    assert any(m["content"] == "Keling, uchrashamiz!" for m in convo)


def test_stories_api(client: TestClient):
    """POST /api/stories posts 24h story, GET lists active stories."""
    post_res = client.post(
        "/api/stories",
        json={
            "user_id": 2,
            "media_url": "https://images.unsplash.com/photo-gym.jpg",
            "caption": "Workout time!",
        },
    )
    assert post_res.status_code == 201
    assert post_res.json()["caption"] == "Workout time!"

    list_res = client.get("/api/stories")
    assert list_res.status_code == 200
    stories = list_res.json()
    assert len(stories) >= 1
