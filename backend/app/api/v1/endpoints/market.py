"""
Market data endpoints.

Handles external API integrations for market data.
"""

from typing import Any

from fastapi import APIRouter, Depends

from app.integrations.market_api import market_api
from app.models.user_model import User
from app.api.v1.endpoints.users import get_current_user

router = APIRouter()


@router.get("/price")
async def get_market_price(
    *,
    current_user: User = Depends(get_current_user),
) -> Any:
    """
    Get cryptocurrency market prices.

    Fetches current prices from CoinGecko API with retry logic.
    """
    prices = await market_api.get_crypto_prices()
    return {
        "success": True,
        "data": prices,
        "message": "Market prices retrieved successfully",
    }