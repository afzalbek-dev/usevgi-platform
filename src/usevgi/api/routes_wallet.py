"""Virtual Wallet, Coins, and Gifts API routes."""

from fastapi import APIRouter, Depends, HTTPException, Query
from usevgi.models.user import UserProfile
from usevgi.models.wallet import SendGiftRequest, GiftTransaction, CoinTopupRequest
from usevgi.database.repository import USevgiRepository
from usevgi.api.dependencies import get_repo

router = APIRouter(prefix="/api/wallet", tags=["Wallet & Gifts"])


@router.post("/topup", response_model=UserProfile)
async def topup_user_coins(
    user_id: int = Query(...),
    payload: CoinTopupRequest = ...,
    repo: USevgiRepository = Depends(get_repo),
):
    """Credit coins to user virtual balance."""
    try:
        return await repo.topup_coins(user_id=user_id, coins=payload.coins)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/send-gift", response_model=GiftTransaction)
async def send_gift(payload: SendGiftRequest, repo: USevgiRepository = Depends(get_repo)):
    """Send virtual gift (rose, heart, diamond) with automatic coin deduction and crediting."""
    try:
        return await repo.send_gift(payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
