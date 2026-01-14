from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.db.database import create_tables
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    description="Crypto price tracking service with Deribit integration",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router)


@app.on_event("startup")
async def startup_event():
    """Initialize database on startup."""
    await create_tables()


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Crypto Service API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "all_prices": "/api/v1/prices?ticker=BTC_USD",
            "last_price": "/api/v1/last-price?ticker=BTC_USD",
            "prices_by_date": "/api/v1/prices/by-date?ticker=BTC_USD&start_date=2024-01-01 00:00:00"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
