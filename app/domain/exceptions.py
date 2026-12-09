class DomainError(Exception):
    """Базовое исключение домена."""


class AlreadyExists(DomainError):
    def __init__(self, entity: str, field: str):
        self.entity = entity
        self.field = field
        super().__init__(f"{entity}.{field} already exists")


class NotFound(DomainError):
    def __init__(self, entity: str, field: str, value):
        self.entity = entity
        self.field = field
        self.value = value
        super().__init__(f"{entity} with {field}={value!r} not found")


class InvalidCredentials(DomainError):
    pass


class PermissionDenied(DomainError):
    pass