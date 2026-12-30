"""Business operations for seating."""
from app.repositories.seating import repository
from app.errors import DomainError
from app.repositories import guests, rsvps

TABLE_CAPACITY = 8

def validate(payload: dict, record_id: int | None = None):
    guests.repository.get(payload["guest_id"])
    accepted = any(r["guest_id"] == payload["guest_id"] and r["status"] == "accepted"
                   for r in rsvps.repository.list())
    if not accepted:
        raise DomainError("Only guests with accepted RSVPs can be seated")
    occupied = sum(s["table_number"] == payload["table_number"] and s["id"] != record_id
                   for s in repository.list())
    if occupied >= TABLE_CAPACITY:
        raise DomainError("This table is full", 409)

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
