from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Username:
    value: str

    def __post_init__(self):
        if not (3 <= len(self.value) <= 30):
            raise ValueError("Username must be 3..30 characters")
        if not re.fullmatch(r"[A-Za-z0-9_]+", self.value):
            raise ValueError("Username may contain only letters, digits, underscore")


@dataclass(frozen=True)
class Email:
    value: str

    def __post_init__(self):
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", self.value):
            raise ValueError("Invalid email")


@dataclass(frozen=True)
class RawPassword:
    value: str

    def __post_init__(self):
        if not (6 <= len(self.value) <= 72):
            raise ValueError("Password must be 6..72 characters")
        if len(self.value.encode("utf-8")) > 72:
            raise ValueError("Password too long (max 72 bytes in UTF-8)")


@dataclass(frozen=True)
class PasswordHash:
    value: str


@dataclass(frozen=True)
class Slug:
    value: str

    def __post_init__(self):
        if not re.fullmatch(r"[a-z0-9-]+", self.value):
            raise ValueError("Slug must contain only lowercase letters, digits, hyphens")