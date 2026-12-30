"""Business operations for rsvps."""
from app.repositories.rsvps import repository
from app.errors import DomainError
from app.repositories import guests, seating

def validate(payload: dict, record_id: int | None = None):
    guests.repository.get(payload["guest_id"])
    # A declined RSVP must not retain a seating allocation.
    if payload["status"] != "accepted" and any(s["guest_id"] == payload["guest_id"] for s in seating.repository.list()):
        raise DomainError("Remove the guest's seating allocation before changing the RSVP to a non-accepted status", 409)

def list_records():
    return repository.list()

def get_record(record_id: int):
    return repository.get(record_id)

def create_record(payload: dict):
    validate(payload)
    return repository.create(payload)

def update_record(record_id: int, payload: dict):
    previous = repository.get(record_id)
    if previous["guest_id"] != payload["guest_id"] and any(s["guest_id"] == previous["guest_id"] for s in seating.repository.list()):
        raise DomainError("Remove seating before reassigning this RSVP", 409)
    validate(payload, record_id)
    return repository.update(record_id, payload)

def delete_record(record_id: int):
    previous = repository.get(record_id)
    if any(s["guest_id"] == previous["guest_id"] for s in seating.repository.list()):
        raise DomainError("Remove seating before deleting this RSVP", 409)
    repository.delete(record_id)
