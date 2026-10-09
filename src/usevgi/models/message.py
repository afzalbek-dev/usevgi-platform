"""Realtime-ready Messaging models."""

from datetime import datetime, timezone
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class MessageType(str, Enum):
    TEXT = "text"
    IMAGE = "image"
    VOICE = "voice"


class MessageCreate(BaseModel):
    sender_id: int
    receiver_id: int
    content: str = Field(min_length=1, max_length=2000)
    msg_type: MessageType = MessageType.TEXT
    media_url: Optional[str] = ""


class Message(BaseModel):
    id: int
    sender_id: int
    receiver_id: int
    content: str
    msg_type: MessageType = MessageType.TEXT
    media_url: str = ""
    is_read: bool = False
    created_at: datetime = Field(default_factory=utc_now)
