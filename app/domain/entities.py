from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from app.domain.value_objects import Username, Email, PasswordHash, Slug


@dataclass
class User:
    username: Username
    email: Email
    password_hash: PasswordHash
    bio: Optional[str] = None
    image_url: Optional[str] = None
    is_active: bool = True
    id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


# ===== Game Character Portal =====
@dataclass
class Game:
    slug: str
    name: str
    id: Optional[int] = None
    created_at: Optional[datetime] = None


@dataclass
class Character:
    game_id: int
    slug: str
    name: str
    title: str = ""
    image_url: Optional[str] = None
    id: Optional[int] = None
    created_at: Optional[datetime] = None


@dataclass
class CharacterPhrase:
    character_id: int
    title: str
    text: str
    order: int = 0
    id: Optional[int] = None


@dataclass
class UserPhrase:
    user_id: int
    character_phrase_id: int
    title: str
    text: str
    id: Optional[int] = None
    updated_at: Optional[datetime] = None


@dataclass
class UserSkin:
    user_id: int
    character_id: int
    file_path: str
    is_active: bool = True
    id: Optional[int] = None
    created_at: Optional[datetime] = None


@dataclass
class PudgeRune:
    user_id: int
    count: int = 0
    id: Optional[int] = None