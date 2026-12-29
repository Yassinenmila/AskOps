
from datetime import datetime, timedelta, timezone

from pwdlib import PasswordHash
import jwt

from app.core.config import settings


# PASSWORD HASHING

password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    return password_hash.verify(
        plain_password,
        hashed_password
    )


# JWT TOKEN

def create_access_token(
    data: dict,
    roles: list[str]
) -> str:

    now = datetime.now(timezone.utc)

    expire = now + timedelta(
        minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode = data.copy()

    to_encode.update({
        "iat": now,
        "exp": expire,
        "roles": roles
    })

    encoded_jwt = jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )

    return encoded_jwt
