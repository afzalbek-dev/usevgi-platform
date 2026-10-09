"""Analytics metrics models for USevgi Platform."""

from pydantic import BaseModel


class USevgiAnalytics(BaseModel):
    total_users: int = 0
    total_matches: int = 0
    total_swipes: int = 0
    total_messages: int = 0
    total_gifts_sent: int = 0
    verified_users_count: int = 0
    premium_users_count: int = 0
