from src.user.dependencies import UserRepo


class UserService:
    def __init__(self, repo: UserRepo) -> None:
        self.repo = repo

    async def get_user_by_id(self, id: int):
        return await self.repo.get_by_pk(pk=id)
