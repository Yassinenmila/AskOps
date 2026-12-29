
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from pwdlib import PasswordHash

from app.models.users.model import User
from app.models.users.repository import UserRepository
from app.models.users.mapper import UserMapper
from app.models.users.shemas import UserResponse


password_hash = PasswordHash.recommended()


class UserService:

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = UserRepository(db)

    async def create_user(
        self,
        email: str,
        password: str
    ) -> UserResponse:

        # 1. Vérifier si l'email existe déjà
        existing_user = await self.repository.get_by_email(email)

        if existing_user:
            raise ValueError("Cet email est déjà utilisé.")

        # 2. Hasher le mot de passe
        hashed_password = password_hash.hash(password)

        # 3. Créer l'utilisateur
        user = User(
            email=email,
            hashed_password=hashed_password
        )

        try:
            user = await self.repository.create(user)
            await self.db.commit()
            await self.db.refresh(user)

            return UserMapper.to_response(user)

        except Exception:
            await self.db.rollback()
            raise

    async def get_user_by_id(
        self,
        user_id: UUID
    ) -> UserResponse:

        # 1. Rechercher l'utilisateur
        user = await self.repository.get_by_id(user_id)

        if user is None:
            raise ValueError("Utilisateur introuvable.")

        # 2. Convertir en UserResponse
        return UserMapper.to_response(user)

    async def get_all_users(self) -> list[UserResponse]:

        # 1. Récupérer tous les utilisateurs
        users = await self.repository.get_all()

        # 2. Convertir chaque utilisateur en UserResponse
        return [
            UserMapper.to_response(user)
            for user in users
        ]

    
    async def delete_user(self, user_id: UUID) -> None:
        user = await self.repository.get_by_id(user_id)

        if user is None:
            raise ValueError("Utilisateur introuvable.")

        try:
            await self.repository.delete(user)
            await self.db.commit()

        except Exception:
            await self.db.rollback()
            raise