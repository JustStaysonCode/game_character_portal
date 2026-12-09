from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UserRegisterIn(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)


class UserLoginIn(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    bio: Optional[str] = None
    image_url: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


def user_to_out(user) -> UserOut:
    return UserOut(
        id=user.id,
        username=user.username.value,
        email=user.email.value,
        bio=user.bio,
        image_url=user.image_url,
        created_at=user.created_at,
        updated_at=user.updated_at,
    )


class GameOut(BaseModel):
    id: int
    slug: str
    name: str


class CharacterShortOut(BaseModel):
    id: int
    slug: str
    name: str
    title: str
    image_url: Optional[str] = None


class CharacterListOut(BaseModel):
    game: GameOut
    characters: list[CharacterShortOut]

class PhraseOut(BaseModel):
    id: int
    title: str
    text: str
    order: int


class CharacterDetailOut(BaseModel):
    id: int
    game_id: int
    slug: str
    name: str
    title: str
    image_url: Optional[str] = None
    phrases: list[PhraseOut] = []