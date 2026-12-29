
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.users.model import User
from app.models.users.repository import UserRepository
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)


class AuthService:

    def __init__(self, db: AsyncSession):
        self.repository = UserRepository(db)
        self.db = db

    async def register(self, email: str, password: str):

        # 1. Vérifier si l'utilisateur existe déjà
        existing_user = await self.repository.get_by_email(email)

        if existing_user:
            raise ValueError("Cet email est déjà utilisé")

        # 2. Hasher le mot de passe
        hashed_password = hash_password(password)

        # 3. Créer l'utilisateur
        user = User(
            email=email,
            hashed_password=hashed_password,
            is_active=True,
            role="USER"
        )

        try:
            await self.repository.create(user)
            await self.db.commit()
            await self.db.refresh(user)

        except Exception:
            await self.db.rollback()
            raise

        # 4. Générer le JWT
        token = create_access_token(
            data={"sub": str(user.id)},
            roles=[user.role]
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }

    async def login(self, email: str, password: str):

        # 1. Rechercher l'utilisateur
        user = await self.repository.get_by_email(email)

        if not user:
            raise ValueError("Email ou mot de passe incorrect")

        # 2. Vérifier le mot de passe
        if not verify_password(password, user.hashed_password):
            raise ValueError("Email ou mot de passe incorrect")

        # 3. Vérifier si le compte est actif
        if not user.is_active:
            raise ValueError("Ce compte est désactivé")

        # 4. Générer le JWT
        token = create_access_token(
            data={"sub": str(user.id)},
            roles=[user.role]
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }
