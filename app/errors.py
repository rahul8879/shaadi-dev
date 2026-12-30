"""Business-level errors translated by FastAPI's exception handler."""
class DomainError(Exception):
    def __init__(self, message: str, status: int = 400):
        super().__init__(message)
        self.status = status
