from sqlalchemy import Column, Integer, String, Float, BigInteger, DateTime
from sqlalchemy.sql import func
from datetime import datetime
from app.db.session import Base


class PriceData(Base):
    """Model for storing cryptocurrency price data."""
    
    __tablename__ = "price_data"
    
    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String(10), nullable=False, index=True)
    price = Column(Float, nullable=False)
    timestamp = Column(BigInteger, nullable=False, index=True)  # UNIX timestamp
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<PriceData(ticker={self.ticker}, price={self.price}, timestamp={self.timestamp})>"
