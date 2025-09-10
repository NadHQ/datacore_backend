from collections.abc import AsyncGenerator
from typing import Any

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from src.core.config import get_config

config = get_config()

engine = create_async_engine(config.DB_URL, echo=True)
async_session_maker = async_sessionmaker(
    engine,
    expire_on_commit=False,
    class_=AsyncSession,
)


async def get_session() -> AsyncGenerator[AsyncSession, Any]:
    async with async_session_maker() as session:
        try:
            yield session
        except:
            await session.rollback()
            raise


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)
