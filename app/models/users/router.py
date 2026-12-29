
from fastapi import APIRouter, Depends ,status , HTTPException
from uuid import UUID
from app.core.dependencies import get_current_user
from app.models.users.model import User
from app.models.users.shemas import UserResponse
from app.core.dependencies import require_role
from app.core.dependencies import get_current_user, require_role
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.users.service import UserService
from app.core.database import get_db


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get(
    "/me",
    response_model=UserResponse
)
async def get_current_user_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user

@router.get(
    "/",
    response_model=list[UserResponse],
    dependencies=[Depends(require_role("ADMIN"))]
)
async def get_all_users(
    db: AsyncSession = Depends(get_db)
):
    service = UserService(db)

    return await service.get_all_users()

@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_role("ADMIN"))]
)
async def delete_user(
    user_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    service = UserService(db)

    try:
        await service.delete_user(user_id)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )