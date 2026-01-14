import aiohttp
import asyncio
from typing import Optional
from app.core.config import settings


class DeribitClient:
    """Async client for Deribit API."""
    
    def __init__(self, base_url: str = settings.deribit_api_url):
        self.base_url = base_url
        self.session: Optional[aiohttp.ClientSession] = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def get_index_price(self, ticker: str) -> float:
        """
        Get index price for a specific ticker.
        
        Args:
            ticker: Currency ticker (e.g., 'btc_usd', 'eth_usd')
            
        Returns:
            Index price as float
            
        Raises:
            ValueError: If ticker is invalid
            aiohttp.ClientError: If API request fails
        """
        if not ticker or not isinstance(ticker, str):
            raise ValueError("Ticker must be a non-empty string")
        
        ticker = ticker.lower()
        if ticker not in ['btc_usd', 'eth_usd']:
            raise ValueError("Supported tickers: btc_usd, eth_usd")
        
        if not self.session:
            raise RuntimeError("Client session not initialized. Use async context manager.")
        
        endpoint = f"{self.base_url}/public/get_index_price"
        params = {"index_name": ticker}
        
        try:
            async with self.session.get(endpoint, params=params) as response:
                response.raise_for_status()
                data = await response.json()
                
                if data.get("error"):
                    raise ValueError(f"API Error: {data['error']}")
                
                return float(data["result"]["index_price"])
                
        except aiohttp.ClientError as e:
            raise aiohttp.ClientError(f"Failed to fetch price for {ticker}: {e}")
        except (KeyError, ValueError) as e:
            raise ValueError(f"Invalid response format for {ticker}: {e}")


async def get_deribit_client() -> DeribitClient:
    """Factory function to create DeribitClient instance."""
    return DeribitClient()
