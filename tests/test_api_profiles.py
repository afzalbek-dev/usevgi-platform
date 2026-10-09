"""Tests for Profiles REST API."""

from starlette.testclient import TestClient


def test_create_profile_success(client: TestClient):
    """POST /api/profiles registers new valid adult profile."""
    payload = {
        "username": "sarvar_uz",
        "email": "sarvar@mail.com",
        "full_name": "Sarvar Ruziev",
        "age": 24,
        "gender": "male",
        "looking_for": "female",
        "city": "Namangan",
        "interests": ["Football", "Cinema"],
    }
    res = client.post("/api/profiles", json=payload)
    assert res.status_code == 201
    data = res.json()
    assert data["username"] == "sarvar_uz"
    assert data["age"] == 24
    assert data["coins_balance"] == 100
    uid = data["id"]

    # Retrieve
    get_res = client.get(f"/api/profiles/{uid}")
    assert get_res.status_code == 200
    assert get_res.json()["city"] == "Namangan"


def test_create_profile_underage_rejection(client: TestClient):
    """Pydantic validates age >= 18; underage requests return 422."""
    payload = {
        "username": "teen_user",
        "email": "teen@mail.com",
        "full_name": "Teen User",
        "age": 16,  # Under 18
        "gender": "female",
    }
    res = client.post("/api/profiles", json=payload)
    assert res.status_code == 422


def test_update_profile(client: TestClient):
    """PATCH /api/profiles/{id} updates bio and preferences."""
    patch_res = client.patch(
        "/api/profiles/1",
        json={"bio": "New bio update", "is_premium": True},
    )
    assert patch_res.status_code == 200
    assert patch_res.json()["bio"] == "New bio update"
    assert patch_res.json()["is_premium"] is True


def test_profile_not_found(client: TestClient):
    """404 returned for non-existent profile."""
    assert client.get("/api/profiles/999999").status_code == 404
    assert client.patch("/api/profiles/999999", json={"bio": "test"}).status_code == 404
