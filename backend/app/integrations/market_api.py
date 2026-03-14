"""
Market data API integration.

Handles external API calls to fetch market data with retry logic.
"""

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)


class MarketAPI:
    """Client for market data API integration."""

    def __init__(self):
        self.base_url = settings.COINGECKO_API_URL
        self.timeout = httpx.Timeout(5.0)  # 5 second timeout

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=10),
        retry=retry_if_exception_type((httpx.TimeoutException, httpx.HTTPStatusError)),
    )
    async def get_crypto_prices(self) -> dict:
        """
        Fetch cryptocurrency prices from CoinGecko API.

        Returns:
            dict: Price data for cryptocurrencies

        Raises:
            httpx.HTTPStatusError: If API returns error status
            httpx.TimeoutException: If request times out
        """
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            url = f"{self.base_url}/simple/price"
            params = {
                "ids": "bitcoin,ethereum",
                "vs_currencies": "usd",
            }

            logger.info("Fetching crypto prices from external API", extra={"url": url})

            response = await client.get(url, params=params)
            response.raise_for_status()

            data = response.json()

            logger.info("Successfully fetched crypto prices", extra={"data": data})

            return data


# Create API client instance
market_api = MarketAPI()