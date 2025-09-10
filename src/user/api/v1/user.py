from fastapi import APIRouter

from src.user.dependencies import UserServiceDep
from src.user.schemas.user import BaseUser

v1_router = APIRouter(prefix="/user")


@v1_router.get(path="/{user_id}/", response_model=BaseUser)
async def get_user_by_id(user_id: int, service: UserServiceDep):
    return await service.get_user_by_id(id=user_id)
