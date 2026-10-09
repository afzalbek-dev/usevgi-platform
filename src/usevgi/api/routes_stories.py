"""24-Hour Stories social API routes."""

from typing import List
from fastapi import APIRouter, Depends
from usevgi.models.story import Story, StoryCreate
from usevgi.database.repository import USevgiRepository
from usevgi.api.dependencies import get_repo

router = APIRouter(prefix="/api/stories", tags=["Stories"])


@router.post("", response_model=Story, status_code=201)
async def post_story(payload: StoryCreate, repo: USevgiRepository = Depends(get_repo)):
    """Publish photo/video story valid for 24 hours."""
    return await repo.post_story(payload)


@router.get("", response_model=List[Story])
async def list_active_stories(repo: USevgiRepository = Depends(get_repo)):
    """Retrieve all non-expired active stories from the community."""
    return await repo.get_active_stories()
