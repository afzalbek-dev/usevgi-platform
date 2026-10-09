"""User profiles management API routes."""

from fastapi import APIRouter, Depends, HTTPException
from usevgi.models.user import UserProfile, UserProfileCreate, UserProfileUpdate
from usevgi.database.repository import USevgiRepository
from usevgi.api.dependencies import get_repo

router = APIRouter(prefix="/api/profiles", tags=["Profiles & Users"])


@router.post("", response_model=UserProfile, status_code=201)
async def create_profile(payload: UserProfileCreate, repo: USevgiRepository = Depends(get_repo)):
    """Create new profile. Requires age >= 18."""
    return await repo.create_user(payload)


@router.get("/{user_id}", response_model=UserProfile)
async def get_profile(user_id: int, repo: USevgiRepository = Depends(get_repo)):
    profile = await repo.get_user(user_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile


@router.patch("/{user_id}", response_model=UserProfile)
async def update_profile(
    user_id: int, payload: UserProfileUpdate, repo: USevgiRepository = Depends(get_repo)
):
    updated = await repo.update_user(user_id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="Profile not found")
    return updated
