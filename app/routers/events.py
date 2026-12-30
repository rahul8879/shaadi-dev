"""HTTP routes for events."""
from fastapi import APIRouter
from app.schemas.events import Event
from app.services import events as service

router = APIRouter(prefix="/api/events", tags=["events"])

@router.get("")
def list_records():
    return service.list_records()

@router.get("/{record_id}")
def get_record(record_id: int):
    return service.get_record(record_id)

@router.post("", status_code=201)
def create_record(payload: Event):
    return service.create_record(payload.model_dump(mode="json"))

@router.put("/{record_id}")
def update_record(record_id: int, payload: Event):
    return service.update_record(record_id, payload.model_dump(mode="json"))

@router.delete("/{record_id}", status_code=204)
def delete_record(record_id: int):
    service.delete_record(record_id)
