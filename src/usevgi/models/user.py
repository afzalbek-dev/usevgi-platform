"""User profile, identity, and preference models."""

from datetime import datetime, timezone
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class LookingFor(str, Enum):
    MALE = "male"
    FEMALE = "female"
    EVERYONE = "everyone"


class UserProfileCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: str = Field(min_length=5, max_length=120)
    full_name: str = Field(min_length=1, max_length=100)
    age: int = Field(ge=18, le=100, description="Users must be at least 18 years old")
    gender: Gender = Gender.MALE
    looking_for: LookingFor = LookingFor.EVERYONE
    bio: Optional[str] = ""
    city: Optional[str] = "Tashkent"
    latitude: Optional[float] = 41.2995
    longitude: Optional[float] = 69.2401
    interests: List[str] = Field(default_factory=list)
    photos: List[str] = Field(default_factory=list)


class UserProfileUpdate(BaseModel):
    full_name: Optional[str] = None
    age: Optional[int] = Field(None, ge=18, le=100)
    bio: Optional[str] = None
    city: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    looking_for: Optional[LookingFor] = None
    interests: Optional[List[str]] = None
    photos: Optional[List[str]] = None
    is_premium: Optional[bool] = None


class UserProfile(BaseModel):
    id: int
    username: str
    email: str
    full_name: str
    age: int
    gender: Gender
    looking_for: LookingFor
    bio: str = ""
    city: str = ""
    latitude: float = 0.0
    longitude: float = 0.0
    interests: List[str] = Field(default_factory=list)
    photos: List[str] = Field(default_factory=list)
    coins_balance: int = 100  # Welcome coins
    is_verified: bool = False
    is_premium: bool = False
    is_active: bool = True
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)


class UserCandidate(BaseModel):
    """Candidate profile viewed during discovery/swipe flow."""
    profile: UserProfile
    distance_km: float
    compatibility_score: int  # 0-100 percentage
    mutual_interests: List[str] = Field(default_factory=list)
