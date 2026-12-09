from datetime import datetime, timedelta, timezone
from typing import Optional

from jose import jwt

from app.config import settings
from app.domain.ports import TokenService


class JwtTokenService(TokenService):
    def create(self, user_id: int) -> str:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.access_token_expire_minutes
        )
        return jwt.encode(
            {"sub": str(user_id), "exp": expire},
            settings.secret_key,
            algorithm=settings.algorithm,
        )

    def decode(self, token: str) -> Optional[int]:
        try:
            payload = jwt.decode(
                token, settings.secret_key, algorithms=[settings.algorithm]
            )
            return int(payload["sub"])
        except Exception:
            return None