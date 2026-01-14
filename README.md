# Crypto Service - Deribit Price Tracking

A production-ready service for tracking cryptocurrency prices from Deribit exchange with periodic data collection and REST API for data access.

## 🏗️ Architecture Overview

The application follows clean architecture principles with clear separation of concerns:

```
crypto_service/
├── app/
│   ├── api/            # FastAPI routers and schemas
│   ├── core/           # Configuration and settings
│   ├── db/             # Database models and session management
│   ├── services/       # Business logic (Deribit client, price service)
│   ├── tasks/          # Celery tasks for periodic operations
│   └── main.py         # FastAPI application entry point
├── worker/             # Celery worker configuration
├── tests/              # Unit tests (optional)
├── docker-compose.yml  # Multi-container deployment
├── Dockerfile          # Application container
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🚀 Features

- **Periodic Price Collection**: Automatically fetches BTC_USD and ETH_USD prices every minute
- **RESTful API**: GET-only endpoints with mandatory ticker parameter
- **Async Architecture**: Full async/await support for optimal performance
- **Database Persistence**: PostgreSQL with SQLAlchemy 2.0 ORM
- **Task Queue**: Celery with Redis for reliable background processing
- **Containerized**: Docker Compose deployment with health checks
- **Clean Code**: No global variables, proper OOP design, comprehensive error handling

## 📋 API Endpoints

All endpoints require a `ticker` query parameter (BTC_USD or ETH_USD):

### 1. Get All Prices
```
GET /api/v1/prices?ticker=BTC_USD
```
Returns all saved price data for the specified ticker.

### 2. Get Last Price
```
GET /api/v1/last-price?ticker=ETH_USD
```
Returns the most recent price for the specified ticker.

### 3. Get Prices by Date Range
```
GET /api/v1/prices/by-date?ticker=BTC_USD&start_date=2024-01-01 00:00:00&end_date=2024-01-02 00:00:00
```
Returns prices within the specified date range (optional filters).

## 🛠️ Technology Stack

- **Python 3.11+**: Modern Python with async/await support
- **FastAPI**: High-performance async web framework
- **PostgreSQL**: Robust relational database
- **SQLAlchemy 2.0**: Modern async ORM
- **Celery**: Distributed task queue
- **Redis**: Message broker and cache
- **aiohttp**: Async HTTP client for Deribit API
- **Docker**: Containerization and deployment

## 📦 Installation & Setup

### Prerequisites
- Docker and Docker Compose
- Git

### Quick Start with Docker

1. **Clone the repository:**
```bash
git clone <repository-url>
cd crypto_service
```

2. **Configure environment (optional):**
```bash
cp .env.example .env
# Edit .env with your preferences
```

3. **Start all services:**
```bash
docker-compose up -d
```

4. **Verify services:**
```bash
# Check API health
curl http://localhost:8000/health

# Check API documentation
open http://localhost:8000/docs
```

### Manual Installation

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Set up PostgreSQL and Redis:**
```bash
# PostgreSQL
createdb crypto_service

# Redis (default configuration)
redis-server
```

3. **Run database migrations:**
```bash
python -c "from app.db.database import create_tables; import asyncio; asyncio.run(create_tables())"
```

4. **Start services:**
```bash
# Terminal 1: FastAPI application
uvicorn app.main:app --reload

# Terminal 2: Celery worker
celery -A app.tasks.celery_app worker --loglevel=info

# Terminal 3: Celery beat scheduler
celery -A app.tasks.celery_app beat --loglevel=info
```

## 🧪 Testing

Run tests with:
```bash
pytest tests/ -v
```

## 📊 Monitoring

- **API Health**: `GET /health`
- **Celery Monitoring**: Use Flower (optional addition)
- **Database**: Connect to PostgreSQL on port 5432
- **Redis**: Connect to Redis on port 6379

## 🔧 Configuration

Environment variables:
- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `DERIBIT_API_URL`: Deribit API endpoint
- `DEBUG`: Enable debug mode
- `APP_NAME`: Application name

## 🏛️ Design Decisions

### 1. **FastAPI over Flask/Django**
**Decision**: Chose FastAPI for its native async support, automatic OpenAPI documentation, and high performance.
**Rationale**: The application requires concurrent HTTP requests and background tasks, making FastAPI's async capabilities ideal. Automatic API docs reduce development overhead.

### 2. **Celery + Redis for Background Tasks**
**Decision**: Used Celery with Redis as message broker for periodic price fetching.
**Rationale**: Celery provides reliable task distribution, retry mechanisms, and monitoring capabilities. Redis offers high-performance message queuing with minimal setup complexity.

### 3. **PostgreSQL with SQLAlchemy 2.0**
**Decision**: PostgreSQL as primary database with SQLAlchemy 2.0 async ORM.
**Rationale**: PostgreSQL offers robust data integrity, excellent JSON support, and proven reliability. SQLAlchemy 2.0 provides modern async support while maintaining database agnosticism.

### 4. **aiohttp for Deribit Client**
**Decision**: Implemented custom async client using aiohttp instead of requests.
**Rationale**: aiohttp provides native async support, connection pooling, and better performance for I/O-bound operations like API calls.

### 5. **Clean Architecture Layers**
**Decision**: Separated concerns into distinct layers (api, services, db, tasks).
**Rationale**: This separation improves maintainability, testability, and follows SOLID principles. Each layer has a single responsibility, making the codebase easier to understand and modify.

### 6. **Docker Compose Multi-Container**
**Decision**: Containerized each service (app, worker, beat, postgres, redis) separately.
**Rationale**: Microservices approach allows independent scaling, better resource utilization, and mirrors production deployment patterns.

### 7. **GET-Only API Design**
**Decision**: Implemented only GET endpoints as specified in requirements.
**Rationale**: Simplifies security model, aligns with read-only data access pattern, and reduces attack surface.

### 8. **UNIX Timestamp Storage**
**Decision**: Store timestamps as UNIX integers rather than datetime objects.
**Rationale**: Universal compatibility, timezone independence, and efficient indexing/queries.

### 9. **Environment-Based Configuration**
**Decision**: Used pydantic-settings for configuration management.
**Rationale**: Type-safe configuration, environment variable support, and validation at startup.

### 10. **Error Handling Strategy**
**Decision**: Comprehensive error handling with proper HTTP status codes.
**Rationale**: Provides clear feedback to API consumers, enables debugging, and maintains service reliability.

## 🔄 Data Flow

1. **Celery Beat** triggers `fetch_crypto_prices` task every minute
2. **Deribit Client** fetches BTC_USD and ETH_USD prices asynchronously
3. **Price Service** validates and stores data in PostgreSQL
4. **FastAPI** provides REST endpoints for data access
5. **Clients** query data via GET endpoints with ticker parameter

## 🚀 Production Considerations

- **Scaling**: Use multiple worker instances for high-throughput scenarios
- **Monitoring**: Implement logging, metrics, and health checks
- **Security**: Add authentication, rate limiting, and input validation
- **Backup**: Regular database backups and point-in-time recovery
- **CI/CD**: Automated testing and deployment pipelines

## 📝 License

This project is part of a technical assessment for Junior+ Backend Developer position.

## 🤝 Contributing

Follow the existing code patterns, maintain test coverage, and update documentation for any changes.
