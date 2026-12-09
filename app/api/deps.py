from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.application.use_cases.auth import LoginUser, RegisterUser
from app.infrastructure.db.session import SessionLocal
from app.infrastructure.repositories.sql_user_repository import SqlUserRepository
from app.infrastructure.security.jwt_service import JwtTokenService
from app.infrastructure.security.password_hasher import BcryptPasswordHasher

bearer_scheme = HTTPBearer(auto_error=False)

_hasher = BcryptPasswordHasher()
_tokens = JwtTokenService()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_register_uc(db: Session = Depends(get_db)) -> RegisterUser:
    return RegisterUser(
        user_repo=SqlUserRepository(db),
        password_hasher=_hasher,
        token_service=_tokens,
    )


def get_login_uc(db: Session = Depends(get_db)) -> LoginUser:
    return LoginUser(
        user_repo=SqlUserRepository(db),
        password_hasher=_hasher,
        token_service=_tokens,
    )


def get_current_user(
    creds: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: Session = Depends(get_db),
):
    if creds is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Требуется авторизация")
    user_id = _tokens.decode(creds.credentials)
    if user_id is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Недействительный токен")
    user = SqlUserRepository(db).get_by_id(user_id)
    if user is None or not user.is_active:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Пользователь не найден")
    return user