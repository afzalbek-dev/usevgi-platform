"""Mutual Matches API routes."""

from typing import List
from fastapi import APIRouter, Depends, Query
from usevgi.models.user import UserProfile
from usevgi.database.repository import USevgiRepository
from usevgi.api.dependencies import get_repo

router = APIRouter(prefix="/api/matches", tags=["Matches"])


@router.get("", response_model=List[UserProfile])
async def list_matches(
    user_id: int = Query(..., description="User ID to list matches for"),
    repo: USevgiRepository = Depends(get_repo),
):
    """Retrieve list of mutual active matches for user."""
    return await repo.get_matches(user_id=user_id)
