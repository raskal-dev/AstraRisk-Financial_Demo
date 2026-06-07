from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from src.shared.config.settings import settings

DATABASE_URL = (
  f"postgresql+asyncpg://{settings.POSTGRES_USER}:"
  f"{settings.POSTGRES_PASSWORD}@{settings.POSTGRES_HOST}:"
  f"{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}"
)

engine = create_async_engine(
  DATABASE_URL,
  echo=True,
  future=True,
)

AsyncSessionLocal = async_sessionmaker(
  bind=engine,
  class_=AsyncSession,
  expire_on_commit=False,
)