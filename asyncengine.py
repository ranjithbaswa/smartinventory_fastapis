"""
Database session management with async SQLAlchemy.
"""

from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import NullPool

from config import settings
# print("DATABASE URL:", settings.APP_DATABASE_URL)
db_url = settings.DATABASE_URL

# convert driver
db_url = db_url.replace("postgresql://", "postgresql+asyncpg://")

# remove unsupported parameter
db_url = db_url.replace("?sslmode=disable", "")`


# Create async engine
engine = create_async_engine(
    db_url,
    echo=settings.DEBUG,
    pool_size=settings.DATABASE_POOL_SIZE,
    max_overflow=settings.DATABASE_MAX_OVERFLOW,
    pool_pre_ping=True,  # Verify connections before use
)
# For testing, use NullPool
test_engine = create_async_engine(
    db_url,
    echo=settings.DEBUG,
    poolclass=NullPool,
)

# Session factory
async_session_factory = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)

# Alias for backwards compatibility
async_session_maker = async_session_factory


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency for getting async database session.

    Usage:
        @router.get("/items")
        async def get_items(db: AsyncSession = Depends(get_db)):
            ...
    """
    async with async_session_factory() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()