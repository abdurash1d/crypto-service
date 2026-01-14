from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class PriceDataResponse(BaseModel):
    """Response model for price data."""
    id: int
    ticker: str = Field(..., description="Currency ticker (e.g., BTC_USD, ETH_USD)")
    price: float = Field(..., description="Price value")
    timestamp: int = Field(..., description="UNIX timestamp")
    created_at: datetime = Field(..., description="Record creation time")
    
    class Config:
        from_attributes = True


class PriceListResponse(BaseModel):
    """Response model for price data list."""
    prices: List[PriceDataResponse]
    count: int = Field(..., description="Total number of records")
    ticker: str = Field(..., description="Requested ticker")


class LastPriceResponse(BaseModel):
    """Response model for last price."""
    ticker: str = Field(..., description="Currency ticker")
    price: float = Field(..., description="Latest price")
    timestamp: int = Field(..., description="UNIX timestamp of the price")
    created_at: datetime = Field(..., description="Record creation time")
