import bcrypt

from app.domain.ports import PasswordHasher


class BcryptPasswordHasher(PasswordHasher):
    def hash(self, raw: str) -> str:
        hashed = bcrypt.hashpw(raw.encode("utf-8"), bcrypt.gensalt())
        return hashed.decode("utf-8")

    def verify(self, raw: str, hashed: str) -> bool:
        try:
            return bcrypt.checkpw(raw.encode("utf-8"), hashed.encode("utf-8"))
        except Exception:
            return False