"""Tests for Matchmaking, Geolocation, and Similarity Engine."""

from datetime import datetime, timezone
from usevgi.engine.matchmaking import (
    haversine_distance,
    calculate_interest_similarity,
    MatchmakingEngine,
)
from usevgi.models.user import UserProfile, Gender, LookingFor


def test_haversine_distance():
    # Identical coordinates
    d_same = haversine_distance(41.2995, 69.2401, 41.2995, 69.2401)
    assert d_same == 0.0

    # Tashkent to Samarkand approx 265 - 280 km
    d_sam = haversine_distance(41.2995, 69.2401, 39.6542, 66.9597)
    assert 250.0 < d_sam < 300.0


def test_interest_similarity():
    i1 = ["Coffee", "Art", "Travel", "Music"]
    i2 = ["Art", "Music", "Photography"]

    score, mutual = calculate_interest_similarity(i1, i2)
    assert "art" in mutual
    assert "music" in mutual
    assert len(mutual) == 2
    assert score > 40

    # Disjoint interests
    empty_score, empty_mutual = calculate_interest_similarity([], ["Tech"])
    assert empty_score == 30
    assert len(empty_mutual) == 0


def test_candidate_evaluation():
    viewer = UserProfile(
        id=1,
        username="u1",
        email="u1@test.com",
        full_name="User One",
        age=25,
        gender=Gender.MALE,
        looking_for=LookingFor.FEMALE,
        latitude=41.2995,
        longitude=69.2401,
        interests=["Coffee", "Travel"],
        coins_balance=100,
        is_verified=True,
    )
    candidate = UserProfile(
        id=2,
        username="u2",
        email="u2@test.com",
        full_name="User Two",
        age=24,
        gender=Gender.FEMALE,
        looking_for=LookingFor.MALE,
        latitude=41.3111,
        longitude=69.2797,
        interests=["Coffee", "Books"],
        coins_balance=100,
        is_verified=True,
    )

    card = MatchmakingEngine.evaluate_candidate(viewer, candidate)
    assert card.distance_km < 10.0  # Same city
    assert "coffee" in card.mutual_interests
    assert card.compatibility_score > 50
