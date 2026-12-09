from app.domain.entities import User
from app.domain.exceptions import AlreadyExists, InvalidCredentials
from app.domain.ports import UserRepository, PasswordHasher, TokenService
from app.domain.value_objects import Username, Email, RawPassword, PasswordHash


class RegisterUser:
    """Use case: зарегистрировать нового пользователя."""

    def __init__(
        self,
        user_repo: UserRepository,
        password_hasher: PasswordHasher,
        token_service: TokenService,
    ):
        self.user_repo = user_repo
        self.password_hasher = password_hasher
        self.token_service = token_service

    def execute(self, username: str, email: str, raw_password: str) -> tuple[User, str]:
        uname = Username(username)
        mail = Email(email)
        raw = RawPassword(raw_password)

        if self.user_repo.get_by_username(uname):
            raise AlreadyExists("user", "username")
        if self.user_repo.get_by_email(mail):
            raise AlreadyExists("user", "email")

        hashed = PasswordHash(self.password_hasher.hash(raw.value))
        user = User(username=uname, email=mail, password_hash=hashed)
        saved = self.user_repo.add(user)

        return saved, self.token_service.create(saved.id)


class LoginUser:
    """Use case: аутентифицировать пользователя."""

    def __init__(
        self,
        user_repo: UserRepository,
        password_hasher: PasswordHasher,
        token_service: TokenService,
    ):
        self.user_repo = user_repo
        self.password_hasher = password_hasher
        self.token_service = token_service

    def execute(self, email: str, raw_password: str) -> tuple[User, str]:
        user = self.user_repo.get_by_email(Email(email))
        if not user or not self.password_hasher.verify(
            raw_password, user.password_hash.value
        ):
            raise InvalidCredentials()
        return user, self.token_service.create(user.id)