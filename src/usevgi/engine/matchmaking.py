"""Smart matchmaking, geolocation distance, and compatibility scoring engine."""

import math
from typing import List, Tuple, Set
from usevgi.models.user import UserProfile, UserCandidate


def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate great-circle distance between two GPS coordinates in kilometers."""
    # Earth radius in kilometers
    r = 6371.0

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(delta_phi / 2.0) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2.0) ** 2
    )
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return round(r * c, 1)


def calculate_interest_similarity(
    interests1: List[str], interests2: List[str]
) -> Tuple[int, List[str]]:
    """Compute Jaccard similarity index for interests (0-100 scale)."""
    s1 = {i.strip().lower() for i in interests1 if i.strip()}
    s2 = {i.strip().lower() for i in interests2 if i.strip()}

    if not s1 or not s2:
        return 30, []  # Baseline compatibility

    mutual = sorted(list(s1.intersection(s2)))
    union = s1.union(s2)

    jaccard = len(mutual) / len(union)
    # Scale from 30 to 100
    score = int(30 + (jaccard * 70))
    return min(100, max(10, score)), mutual


class MatchmakingEngine:
    """Evaluates compatibility, calculates proximity, and ranks candidates."""

    @staticmethod
    def evaluate_candidate(viewer: UserProfile, candidate: UserProfile) -> UserCandidate:
        # 1. Geolocation distance
        dist = haversine_distance(
            viewer.latitude, viewer.longitude, candidate.latitude, candidate.longitude
        )

        # 2. Interest compatibility
        interest_score, mutual = calculate_interest_similarity(
            viewer.interests, candidate.interests
        )

        # 3. Age closeness adjustment
        age_diff = abs(viewer.age - candidate.age)
        age_penalty = min(20, age_diff * 2)

        # Combined composite score
        final_score = max(15, min(99, interest_score - age_penalty + (10 if candidate.is_verified else 0)))

        return UserCandidate(
            profile=candidate,
            distance_km=dist,
            compatibility_score=final_score,
            mutual_interests=mutual,
        )
