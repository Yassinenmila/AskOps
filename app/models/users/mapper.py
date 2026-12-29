
from app.models.users.model import User
from app.models.users.shemas import UserResponse


class UserMapper:

    @staticmethod
    def to_response(user: User) -> UserResponse:
        return UserResponse(
            id=user.id,
            email=user.email,
            is_active=user.is_active,
            created_at=user.created_at
        )
