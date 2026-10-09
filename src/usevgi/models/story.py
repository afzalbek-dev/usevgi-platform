"""24-hour Stories social media models."""

from datetime import datetime, timezone, timedelta
from typing import Optional
from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def story_expiry() -> datetime:
    return datetime.now(timezone.utc) + timedelta(hours=24)


class StoryCreate(BaseModel):
    user_id: int
    media_url: str = Field(min_length=5, max_length=500)
    caption: Optional[str] = ""


class Story(BaseModel):
    id: int
    user_id: int
    media_url: str
    caption: str = ""
    views_count: int = 0
    created_at: datetime = Field(default_factory=utc_now)
    expires_at: datetime = Field(default_factory=story_expiry)
