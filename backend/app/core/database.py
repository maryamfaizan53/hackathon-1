"""
Database connection utilities using SQLAlchemy async engine and session management.
Provides async database operations for the FastAPI application.
"""
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.pool import NullPool
from app.core.config import settings
from app.models import Base


# Create async database engine with configurable parameters
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,  # Log SQL queries in debug mode
    pool_pre_ping=True,  # Verify connections before use
    pool_size=5,  # Number of connection objects to maintain in the pool
    max_overflow=10,  # Additional connections beyond pool_size
    pool_recycle=3600,  # Recycle connections after 1 hour
    pool_timeout=30,  # Connection timeout in seconds
    pool_reset_on_return='commit',  # Reset connections when returned to pool
)


# Create async session factory
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,  # Don't expire instances after commit
)


async def get_db_session():
    """
    Dependency function to get database session for FastAPI endpoints.
    Ensures proper session cleanup after use.

    Usage in FastAPI routes:
        @app.get("/users")
        async def get_users(db: AsyncSession = Depends(get_db_session)):
            result = await db.execute(select(User))
            return result.scalars().all()
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


async def init_db():
    """
    Initialize database by creating all tables.
    Should be called on application startup.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def create_all_tables():
    """
    Create all database tables based on model definitions.
    This should typically only be used for testing or initial setup.
    In production, use Alembic for migrations.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def drop_all_tables():
    """
    Drop all database tables.
    WARNING: This will delete all data and should only be used for testing.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


__all__ = ["engine", "AsyncSessionLocal", "get_db_session", "init_db", "create_all_tables", "drop_all_tables"]
