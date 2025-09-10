from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.database import Base


class BaseRepository[T: Base]:
    def __init__(self, session: AsyncSession, model: type[T]) -> None:
        self.session = session
        self.model: type[T] = model

    async def get_by_pk(self, pk: int) -> T | None:
        result = await self.session.execute(select(self.model).where(self.model.id == pk))
        return result.scalar_one_or_none()

    async def list(self) -> list[T] | None:
        pass
