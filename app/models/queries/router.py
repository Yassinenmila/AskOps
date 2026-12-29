
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import get_current_user

from app.models.users.model import User
from app.models.queries.service import QueryService
from app.models.queries.shemas import QueryResponse


router = APIRouter(
    prefix="/queries",
    tags=["Queries"]
)


@router.get(
    "/history",
    response_model=list[QueryResponse]
)
async def get_history(
    skip: int = 0,
    limit: int = 10,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service = QueryService(db)

    return await service.get_user_history(
        user_id=current_user.id,
        skip=skip,
        limit=limit
    )


@router.get(
    "/{query_id}",
    response_model=QueryResponse
)
async def get_query(
    query_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service = QueryService(db)

    try:
        return await service.get_query_by_id(
            query_id=query_id,
            user_id=current_user.id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )


@router.delete("/{query_id}", status_code=204)
async def delete_query(
    query_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service = QueryService(db)

    try:
        await service.delete_query(
            query_id=query_id,
            user_id=current_user.id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
