from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Database
    database_url: str = "postgresql+asyncpg://user:password@localhost/crypto_service"
    
    # Redis
    redis_url: str = "redis://localhost:6379/0"
    
    # Deribit API
    deribit_api_url: str = "https://www.deribit.com/api/v2"
    
    # Application
    app_name: str = "Crypto Service"
    debug: bool = False
    
    class Config:
        env_file = ".env"


settings = Settings()
