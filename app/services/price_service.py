from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc, and_
from sqlalchemy.orm import selectinload
from datetime import datetime
import time

from app.db.models import PriceData
from app.api.schemas import PriceDataResponse, LastPriceResponse


class PriceService:
    """Service for handling price data operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get_all_prices(self, ticker: str) -> List[PriceDataResponse]:
        """
        Get all saved prices for a specific ticker.
        
        Args:
            ticker: Currency ticker (e.g., 'BTC_USD', 'ETH_USD')
            
        Returns:
            List of price data records
        """
        query = select(PriceData).where(
            PriceData.ticker == ticker.upper()
        ).order_by(desc(PriceData.timestamp))
        
        result = await self.session.execute(query)
        price_records = result.scalars().all()
        
        return [PriceDataResponse.model_validate(record) for record in price_records]
    
    async def get_last_price(self, ticker: str) -> Optional[LastPriceResponse]:
        """
        Get the most recent price for a specific ticker.
        
        Args:
            ticker: Currency ticker (e.g., 'BTC_USD', 'ETH_USD')
            
        Returns:
            Last price record or None if not found
        """
        query = select(PriceData).where(
            PriceData.ticker == ticker.upper()
        ).order_by(desc(PriceData.timestamp)).limit(1)
        
        result = await self.session.execute(query)
        price_record = result.scalar_one_or_none()
        
        if not price_record:
            return None
            
        return LastPriceResponse(
            ticker=price_record.ticker,
            price=price_record.price,
            timestamp=price_record.timestamp,
            created_at=price_record.created_at
        )
    
    async def get_prices_by_date_range(
        self, 
        ticker: str, 
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> List[PriceDataResponse]:
        """
        Get prices for a ticker within a date range.
        
        Args:
            ticker: Currency ticker (e.g., 'BTC_USD', 'ETH_USD')
            start_date: Start date for filtering (optional)
            end_date: End date for filtering (optional)
            
        Returns:
            List of price data records within the date range
        """
        conditions = [PriceData.ticker == ticker.upper()]
        
        if start_date:
            start_timestamp = int(start_date.timestamp())
            conditions.append(PriceData.timestamp >= start_timestamp)
            
        if end_date:
            end_timestamp = int(end_date.timestamp())
            conditions.append(PriceData.timestamp <= end_timestamp)
        
        query = select(PriceData).where(
            and_(*conditions)
        ).order_by(desc(PriceData.timestamp))
        
        result = await self.session.execute(query)
        price_records = result.scalars().all()
        
        return [PriceDataResponse.model_validate(record) for record in price_records]
