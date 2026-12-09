from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.entities import User
from app.domain.ports import UserRepository
from app.domain.value_objects import Username, Email, PasswordHash
from app.infrastructure.db.models import UserModel


def _to_domain(m: UserModel) -> User:
    return User(
        id=m.id,
        username=Username(m.username),
        email=Email(m.email),
        password_hash=PasswordHash(m.password_hash),
        bio=m.bio,
        image_url=m.image_url,
        is_active=m.is_active,
        created_at=m.created_at,
        updated_at=m.updated_at,
    )


class SqlUserRepository(UserRepository):
    def __init__(self, session: Session):
        self.session = session

    def get_by_email(self, email: Email) -> Optional[User]:
        row = self.session.scalar(select(UserModel).where(UserModel.email == email.value))
        return _to_domain(row) if row else None

    def get_by_username(self, username: Username) -> Optional[User]:
        row = self.session.scalar(
            select(UserModel).where(UserModel.username == username.value)
        )
        return _to_domain(row) if row else None

    def get_by_id(self, user_id: int) -> Optional[User]:
        row = self.session.get(UserModel, user_id)
        return _to_domain(row) if row else None

    def add(self, user: User) -> User:
        row = UserModel(
            username=user.username.value,
            email=user.email.value,
            password_hash=user.password_hash.value,
            bio=user.bio,
            image_url=user.image_url,
            is_active=user.is_active,
        )
        self.session.add(row)
        self.session.commit()
        self.session.refresh(row)
        return _to_domain(row)