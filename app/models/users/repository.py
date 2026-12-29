
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.users.model import User


class UserRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    # Récupérer un utilisateur par son ID
    async def get_by_id(self, user_id: UUID) -> User | None:

        query = select(User).where(User.id == user_id)

        result = await self.db.execute(query)

        return result.scalar_one_or_none()

    # Récupérer un utilisateur par son email
    async def get_by_email(self, email: str) -> User | None:

        query = select(User).where(User.email == email)

        result = await self.db.execute(query)

        return result.scalar_one_or_none()

    # Créer un utilisateur
    async def create(self, user: User) -> User:

        self.db.add(user)

        await self.db.flush()

        return user

    # Supprimer un utilisateur
    async def delete(self, user: User) -> None:

        await self.db.delete(user)

        await self.db.flush()


    async def get_all(self):
        result = await self.db.execute(
            select(User).order_by(User.created_at.desc())
        )
        return result.scalars().all()