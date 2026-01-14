from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "crypto_service",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=["app.tasks.price_tasks"]
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    beat_schedule={
        "fetch-crypto-prices": {
            "task": "app.tasks.price_tasks.fetch_crypto_prices",
            "schedule": 60.0,  # Run every 60 seconds
        },
    },
)
