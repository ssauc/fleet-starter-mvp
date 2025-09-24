FROM python:3.11-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN pip install --no-cache-dir fastapi uvicorn[standard] pydantic-settings sqlalchemy[asyncio] asyncpg alembic passlib[bcrypt] python-jose[cryptography] celery redis
COPY . /app
