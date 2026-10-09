"""Community and platform analytics API routes."""

from fastapi import APIRouter, Depends
from usevgi.models.analytics import USevgiAnalytics
from usevgi.database.repository import USevgiRepository
from usevgi.api.dependencies import get_repo

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])


@router.get("/overview", response_model=USevgiAnalytics)
async def get_analytics_overview(repo: USevgiRepository = Depends(get_repo)):
    """Retrieve community metrics: total users, matches, messages, and engagement."""
    return await repo.get_analytics()
