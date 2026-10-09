"""Discovery feed and swipe actions API routes."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from usevgi.models.user import UserCandidate
from usevgi.models.match import SwipeRequest, SwipeResponse
from usevgi.database.repository import USevgiRepository
from usevgi.api.dependencies import get_repo

router = APIRouter(prefix="/api/discovery", tags=["Discovery & Swipes"])


@router.get("/feed", response_model=List[UserCandidate])
async def get_discovery_feed(
    user_id: int = Query(..., description="Active user viewing feed"),
    max_distance_km: float = Query(500.0, ge=1.0, le=20000.0, description="Max search radius in km"),
    limit: int = Query(20, ge=1, le=100),
    repo: USevgiRepository = Depends(get_repo),
):
    """Return ranked candidates matching gender preferences, filtered by distance and compatibility."""
    return await repo.get_discovery_candidates(
        viewer_id=user_id, max_distance_km=max_distance_km, limit=limit
    )


@router.post("/swipe", response_model=SwipeResponse)
async def submit_swipe(payload: SwipeRequest, repo: USevgiRepository = Depends(get_repo)):
    """Submit swipe (like, pass, superlike). Returns match status if mutual like occurs."""
    try:
        return await repo.process_swipe(payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
