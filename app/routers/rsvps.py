"""HTTP routes for rsvps."""
from fastapi import APIRouter
from app.schemas.rsvps import RSVP
from app.services import rsvps as service

router = APIRouter(prefix="/api/rsvps", tags=["rsvps"])

@router.get("")
def list_records():
    return service.list_records()

@router.get("/{record_id}")
def get_record(record_id: int):
    return service.get_record(record_id)

@router.post("", status_code=201)
def create_record(payload: RSVP):
    return service.create_record(payload.model_dump(mode="json"))

@router.put("/{record_id}")
def update_record(record_id: int, payload: RSVP):
    return service.update_record(record_id, payload.model_dump(mode="json"))

@router.delete("/{record_id}", status_code=204)
def delete_record(record_id: int):
    service.delete_record(record_id)
