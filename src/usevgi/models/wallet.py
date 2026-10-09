"""Virtual Wallet, Coins, and Gifts models."""

from datetime import datetime, timezone
from enum import Enum
from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


GIFT_PRICES = {
    "rose": 10,
    "heart": 25,
    "chocolate": 50,
    "diamond": 100,
    "supercar": 500,
}


class SendGiftRequest(BaseModel):
    sender_id: int
    receiver_id: int
    gift_type: str = Field(pattern="^(rose|heart|chocolate|diamond|supercar)$")


class GiftTransaction(BaseModel):
    id: int
    sender_id: int
    receiver_id: int
    gift_type: str
    coins_amount: int
    created_at: datetime = Field(default_factory=utc_now)


class CoinTopupRequest(BaseModel):
    coins: int = Field(gt=0, le=100000)
