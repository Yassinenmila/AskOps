
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.queries.model import Query


class QueryRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    # Récupérer une question par son ID
    async def get_by_id(self, query_id: UUID) -> Query | None:

        query = select(Query).where(Query.id == query_id)

        result = await self.db.execute(query)

        return result.scalar_one_or_none()

    # Récupérer une question appartenant à un utilisateur
    async def get_by_id_and_user(
        self,
        query_id: UUID,
        user_id: UUID
    ) -> Query | None:

        query = select(Query).where(
            Query.id == query_id,
            Query.user_id == user_id
        )

        result = await self.db.execute(query)

        return result.scalar_one_or_none()

    # Récupérer l'historique d'un utilisateur
    async def get_by_user_id(
        self,
        user_id: UUID,
        skip: int = 0,
        limit: int = 10
    ) -> list[Query]:

        query = (
            select(Query)
            .where(Query.user_id == user_id)
            .order_by(Query.created_at.desc())
            .offset(skip)
            .limit(limit)
        )

        result = await self.db.execute(query)

        return list(result.scalars().all())

    # Créer une question
    async def create(self, query: Query) -> Query:

        self.db.add(query)

        await self.db.flush()

        return query

    # Supprimer une question
    async def delete(self, query: Query) -> None:

        await self.db.delete(query)

        await self.db.flush()
