from abc import ABC, abstractmethod
from typing import Optional

from app.domain.entities import User, Game, Character, CharacterPhrase
from app.domain.value_objects import Username, Email


class UserRepository(ABC):
    @abstractmethod
    def get_by_email(self, email: Email) -> Optional[User]: ...

    @abstractmethod
    def get_by_username(self, username: Username) -> Optional[User]: ...

    @abstractmethod
    def get_by_id(self, user_id: int) -> Optional[User]: ...

    @abstractmethod
    def add(self, user: User) -> User: ...


class PasswordHasher(ABC):
    @abstractmethod
    def hash(self, raw: str) -> str: ...

    @abstractmethod
    def verify(self, raw: str, hashed: str) -> bool: ...


class TokenService(ABC):
    @abstractmethod
    def create(self, user_id: int) -> str: ...

    @abstractmethod
    def decode(self, token: str) -> Optional[int]: ...


class GameRepository(ABC):
    @abstractmethod
    def get_by_slug(self, slug: str) -> Optional[Game]: ...

    @abstractmethod
    def list_all(self) -> list[Game]: ...


class CharacterRepository(ABC):
    @abstractmethod
    def list_by_game(self, game_id: int) -> list[Character]: ...

    @abstractmethod
    def get_by_game_and_slug(self, game_id: int, slug: str) -> Optional[Character]: ...

    @abstractmethod
    def get_by_slug(self, slug: str) -> Optional[Character]: ...

    @abstractmethod
    def list_phrases(self, character_id: int) -> list[CharacterPhrase]: ...