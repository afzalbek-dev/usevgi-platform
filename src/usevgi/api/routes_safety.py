"""Safety, blocking, and moderation reporting API routes."""

from fastapi import APIRouter, Depends, HTTPException
from usevgi.models.safety import BlockUserRequest, ReportUserRequest, UserReport
from usevgi.database.repository import USevgiRepository
from usevgi.api.dependencies import get_repo

router = APIRouter(prefix="/api/safety", tags=["Safety & Moderation"])


@router.post("/block")
async def block_user(payload: BlockUserRequest, repo: USevgiRepository = Depends(get_repo)):
    """Block user and deactivate mutual matches."""
    try:
        await repo.block_user(payload.blocker_id, payload.blocked_id)
        return {"status": "success", "message": "User blocked successfully"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/report", response_model=UserReport, status_code=201)
async def report_user(payload: ReportUserRequest, repo: USevgiRepository = Depends(get_repo)):
    """Submit safety and abuse report for administrative moderation."""
    return await repo.report_user(payload)
