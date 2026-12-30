"""Business operations for events."""
from app.repositories.events import repository
from app.errors import DomainError

def validate(payload: dict, record_id: int | None = None):
    if not payload["title"].strip() or not payload["venue"].strip():
        raise DomainError("Event title and venue are required")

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
