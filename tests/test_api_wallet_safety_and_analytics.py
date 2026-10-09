"""Tests for Wallet, Gifts, Safety, Moderation, Analytics, and Health endpoints."""

from starlette.testclient import TestClient


def test_wallet_topup_and_gift(client: TestClient):
    """POST /api/wallet/topup adds coins, POST /api/wallet/send-gift transfers gift."""
    topup_res = client.post("/api/wallet/topup?user_id=1", json={"coins": 500})
    assert topup_res.status_code == 200
    assert topup_res.json()["coins_balance"] >= 500

    # Send gift
    gift_res = client.post(
        "/api/wallet/send-gift",
        json={"sender_id": 1, "receiver_id": 2, "gift_type": "diamond"},
    )
    assert gift_res.status_code == 200
    data = gift_res.json()
    assert data["gift_type"] == "diamond"
    assert data["coins_amount"] == 100


def test_safety_block_and_report(client: TestClient):
    """POST /api/safety/block and /report."""
    block_res = client.post(
        "/api/safety/block",
        json={"blocker_id": 1, "blocked_id": 2},
    )
    assert block_res.status_code == 200
    assert block_res.json()["status"] == "success"

    report_res = client.post(
        "/api/safety/report",
        json={"reporter_id": 1, "reported_id": 2, "reason": "Inappropriate bio", "details": "Flagged"},
    )
    assert report_res.status_code == 201
    assert report_res.json()["reason"] == "Inappropriate bio"


def test_analytics_and_health(client: TestClient):
    """GET /health and /api/analytics/overview."""
    h_res = client.get("/health")
    assert h_res.status_code == 200
    h_data = h_res.json()
    assert h_data["status"] == "healthy"
    assert h_data["service"] == "usevgi-platform"
    assert h_data["database"] == "connected"

    a_res = client.get("/api/analytics/overview")
    assert a_res.status_code == 200
    a_data = a_res.json()
    assert "total_users" in a_data
    assert "total_matches" in a_data
    assert "total_messages" in a_data
