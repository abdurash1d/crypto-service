from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from datetime import datetime

from app.db.session import get_async_session
from app.services.price_service import PriceService
from app.api.schemas import PriceListResponse, LastPriceResponse, PriceDataResponse

router = APIRouter(prefix="/api/v1", tags=["prices"])


@router.get("/prices", response_model=PriceListResponse)
async def get_all_prices(
    ticker: str = Query(..., description="Currency ticker (e.g., BTC_USD, ETH_USD)"),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Get all saved data for the specified ticker.
    
    Args:
        ticker: Currency ticker (required query parameter)
        
    Returns:
        List of all price records for the ticker
    """
    price_service = PriceService(session)
    
    try:
        prices = await price_service.get_all_prices(ticker)
        return PriceListResponse(
            prices=prices,
            count=len(prices),
            ticker=ticker.upper()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch prices: {str(e)}")


@router.get("/last-price", response_model=LastPriceResponse)
async def get_last_price(
    ticker: str = Query(..., description="Currency ticker (e.g., BTC_USD, ETH_USD)"),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Get the last price for the specified ticker.
    
    Args:
        ticker: Currency ticker (required query parameter)
        
    Returns:
        Latest price record for the ticker
    """
    price_service = PriceService(session)
    
    try:
        last_price = await price_service.get_last_price(ticker)
        if not last_price:
            raise HTTPException(
                status_code=404, 
                detail=f"No price data found for ticker: {ticker}"
            )
        return last_price
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch last price: {str(e)}")


@router.get("/prices/by-date", response_model=PriceListResponse)
async def get_prices_by_date(
    ticker: str = Query(..., description="Currency ticker (e.g., BTC_USD, ETH_USD)"),
    start_date: Optional[str] = Query(None, description="Start date in ISO format (YYYY-MM-DD HH:MM:SS)"),
    end_date: Optional[str] = Query(None, description="End date in ISO format (YYYY-MM-DD HH:MM:SS)"),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Get prices for the specified ticker with date filtering.
    
    Args:
        ticker: Currency ticker (required query parameter)
        start_date: Optional start date for filtering
        end_date: Optional end date for filtering
        
    Returns:
        List of price records within the specified date range
    """
    price_service = PriceService(session)
    
    try:
        # Parse date strings if provided
        start_dt = None
        end_dt = None
        
        if start_date:
            try:
                start_dt = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
            except ValueError:
                raise HTTPException(
                    status_code=400, 
                    detail=f"Invalid start_date format. Use ISO format: YYYY-MM-DD HH:MM:SS"
                )
        
        if end_date:
            try:
                end_dt = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
            except ValueError:
                raise HTTPException(
                    status_code=400, 
                    detail=f"Invalid end_date format. Use ISO format: YYYY-MM-DD HH:MM:SS"
                )
        
        prices = await price_service.get_prices_by_date_range(ticker, start_dt, end_dt)
        return PriceListResponse(
            prices=prices,
            count=len(prices),
            ticker=ticker.upper()
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch prices by date: {str(e)}")
