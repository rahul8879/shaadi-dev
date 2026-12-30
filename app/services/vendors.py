"""Business operations for vendors."""
from app.repositories.vendors import repository
from app.errors import DomainError

def validate(payload: dict, record_id: int | None = None):
    if not payload["name"].strip() or not payload["category"].strip():
        raise DomainError("Vendor name and category are required")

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
