"""Matchmaking Engine package."""

from usevgi.engine.matchmaking import (
    MatchmakingEngine,
    haversine_distance,
    calculate_interest_similarity,
)

__all__ = [
    "MatchmakingEngine",
    "haversine_distance",
    "calculate_interest_similarity",
]
