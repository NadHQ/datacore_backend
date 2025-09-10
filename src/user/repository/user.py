from sqlalchemy.ext.asyncio import AsyncSession

from src.core.repository import BaseRepository
from src.user.models import User


class UserRepo(BaseRepository[User]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, User)
