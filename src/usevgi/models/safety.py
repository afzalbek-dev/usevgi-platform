"""Safety, Blocking, and Moderation models."""

from datetime import datetime, timezone
from typing import Optional
from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class BlockUserRequest(BaseModel):
    blocker_id: int
    blocked_id: int


class ReportUserRequest(BaseModel):
    reporter_id: int
    reported_id: int
    reason: str = Field(min_length=3, max_length=100)
    details: Optional[str] = ""


class UserReport(BaseModel):
    id: int
    reporter_id: int
    reported_id: int
    reason: str
    details: str = ""
    status: str = "pending"
    created_at: datetime = Field(default_factory=utc_now)
