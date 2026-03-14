"""
Database session management.

Provides async database session creation and management using SQLAlchemy.
"""

from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool, NullPool

from app.core.config import settings
from app.db.base import Base


def _create_engine():
    """Create and configure async database engine based on DATABASE_URL."""
    database_url = settings.DATABASE_URL
    
    if "sqlite" in database_url:
        # SQLite specific configuration
        url = database_url.replace("sqlite://", "sqlite+aiosqlite://")
        return create_async_engine(
            url,
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
            echo=settings.DEBUG,
        )
    else:
        # PostgreSQL configuration
        url = database_url.replace("postgresql://", "postgresql+asyncpg://")
        return create_async_engine(
            url,
            echo=settings.DEBUG,
            pool_pre_ping=True,
            poolclass=NullPool,
        )


# Create async engine
engine = _create_engine()

# Create async session factory
async_session_factory = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency to get database session.

    Yields:
        AsyncSession: Database session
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


async def create_tables() -> None:
    """
    Create all database tables.

    Should be called on application startup.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)