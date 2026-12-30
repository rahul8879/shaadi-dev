"""Business operations for budget."""
from app.repositories.budget import repository
from app.errors import DomainError

def validate(payload: dict, record_id: int | None = None):
    if not payload["item"].strip() or not payload["category"].strip():
        raise DomainError("Budget item and category are required")
    # Overspend is allowed; the dashboard reports it rather than rejecting it.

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
