"""Swipe and Match models."""

from datetime import datetime, timezone
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field
from usevgi.models.user import UserProfile


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class SwipeAction(str, Enum):
    LIKE = "like"
    PASS = "pass"
    SUPERLIKE = "superlike"


class SwipeRequest(BaseModel):
    from_user_id: int
    to_user_id: int
    action: SwipeAction = SwipeAction.LIKE


class Match(BaseModel):
    id: int
    user1_id: int
    user2_id: int
    is_active: bool = True
    matched_at: datetime = Field(default_factory=utc_now)


class SwipeResponse(BaseModel):
    action: SwipeAction
    is_match: bool
    matched_profile: Optional[UserProfile] = None
