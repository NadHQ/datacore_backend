from typing import Annotated

from fastapi import Depends

from src.core.dependencies import SessionDep
from src.user.repository.user import UserRepo
from src.user.service.user import UserService


def get_user_repo(session: SessionDep) -> UserRepo:
    return UserRepo(session=session)


UserRepoDep = Annotated[UserRepo, Depends(get_user_repo)]


def get_user_service(repo: UserRepoDep) -> UserService:
    return UserService(repo=repo)


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
