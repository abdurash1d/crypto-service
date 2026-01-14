import asyncio
import time
from celery import current_task
from app.tasks.celery_app import celery_app
from app.services.deribit_client import get_deribit_client
from app.db.models import PriceData
from app.db.session import AsyncSessionFactory


@celery_app.task(bind=True)
def fetch_crypto_prices(self):
    """
    Periodic task to fetch BTC_USD and ETH_USD prices from Deribit
    and store them in the database.
    """
    async def _fetch_and_store():
        tickers = ['btc_usd', 'eth_usd']
        results = []
        
        async with get_deribit_client() as client:
            async with AsyncSessionFactory() as session:
                for ticker in tickers:
                    try:
                        price = await client.get_index_price(ticker)
                        timestamp = int(time.time())
                        
                        price_data = PriceData(
                            ticker=ticker.upper(),
                            price=price,
                            timestamp=timestamp
                        )
                        
                        session.add(price_data)
                        await session.commit()
                        
                        results.append({
                            'ticker': ticker.upper(),
                            'price': price,
                            'timestamp': timestamp,
                            'status': 'success'
                        })
                        
                    except Exception as e:
                        results.append({
                            'ticker': ticker.upper(),
                            'error': str(e),
                            'status': 'failed'
                        })
                        
                        # Update task state with error info
                        if self.request.id:
                            self.update_state(
                                state='FAILURE',
                                meta={'error': f'Failed to fetch {ticker}: {str(e)}'}
                            )
        
        return results
    
    try:
        return asyncio.run(_fetch_and_store())
    except Exception as e:
        if self.request.id:
            self.update_state(
                state='FAILURE',
                meta={'error': f'Task failed: {str(e)}'}
            )
        raise
