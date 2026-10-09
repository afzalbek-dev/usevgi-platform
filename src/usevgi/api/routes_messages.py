"""Direct messaging and chat history API routes."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from usevgi.models.message import Message, MessageCreate
from usevgi.database.repository import USevgiRepository
from usevgi.api.dependencies import get_repo

router = APIRouter(prefix="/api/messages", tags=["Messages & Conversations"])


@router.post("", response_model=Message, status_code=201)
async def send_message(payload: MessageCreate, repo: USevgiRepository = Depends(get_repo)):
    """Send text, image, or voice message between users."""
    try:
        return await repo.send_message(payload)
    except ValueError as e:
        raise HTTPException(status_code=403, detail=str(e))


@router.get("/conversation", response_model=List[Message])
async def get_conversation(
    user_id: int = Query(..., description="Current user ID"),
    partner_id: int = Query(..., description="Conversation partner user ID"),
    limit: int = Query(50, ge=1, le=100),
    repo: USevgiRepository = Depends(get_repo),
):
    """Retrieve message history between two users and mark incoming messages as read."""
    return await repo.get_conversation(user1_id=user_id, user2_id=partner_id, limit=limit)
