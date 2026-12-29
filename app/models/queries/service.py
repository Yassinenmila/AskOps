
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.queries.model import Query
from app.models.queries.repository import QueryRepository
from app.models.queries.mapper import QueryMapper
from app.models.queries.shemas import QueryResponse


class QueryService:

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = QueryRepository(db)

    async def create_query(
        self,
        user_id: UUID,
        question: str,
        answer: str,
        sources: list[dict]
    ) -> QueryResponse:

        query = Query(
            user_id=user_id,
            question=question,
            answer=answer,
            sources=sources
        )

        try:
            query = await self.repository.create(query)
            await self.db.commit()
            await self.db.refresh(query)

            return QueryMapper.to_response(query)

        except Exception:
            await self.db.rollback()
            raise

    async def get_query_by_id(
        self,
        query_id: UUID,
        user_id: UUID
    ) -> QueryResponse:

        query = await self.repository.get_by_id_and_user(
            query_id=query_id,
            user_id=user_id
        )

        if query is None:
            raise ValueError("Question introuvable.")

        return QueryMapper.to_response(query)

    async def get_user_history(
        self,
        user_id: UUID,
        skip: int = 0,
        limit: int = 10
    ) -> list[QueryResponse]:

        queries = await self.repository.get_by_user_id(
            user_id=user_id,
            skip=skip,
            limit=limit
        )

        return QueryMapper.to_response_list(queries)

    async def delete_query(
        self,
        query_id: UUID,
        user_id: UUID
    ) -> None:

        query = await self.repository.get_by_id_and_user(
            query_id=query_id,
            user_id=user_id
        )

        if query is None:
            raise ValueError("Question introuvable.")

        try:
            await self.repository.delete(query)
            await self.db.commit()

        except Exception:
            await self.db.rollback()
            raise
