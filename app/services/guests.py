"""Business operations for guests."""
from app.repositories.guests import repository
from app.errors import DomainError

def validate(payload: dict, record_id: int | None = None):
    payload["name"] = payload["name"].strip()
    if not payload["name"]:
        raise DomainError("Guest name cannot be blank")
    if payload["email"] and "@" not in payload["email"]:
        raise DomainError("Enter a valid email address")

def list_records():
    return repository.list()

def get_record(record_id: int):
    return repository.get(record_id)

def create_record(payload: dict):
    validate(payload)
    return repository.create(payload)

def update_record(record_id: int, payload: dict):
    repository.get(record_id)
    validate(payload, record_id)
    return repository.update(record_id, payload)

def delete_record(record_id: int):
    repository.delete(record_id)
