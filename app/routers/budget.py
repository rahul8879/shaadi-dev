"""HTTP routes for budget."""
from fastapi import APIRouter
from app.schemas.budget import BudgetItem
from app.services import budget as service

router = APIRouter(prefix="/api/budget", tags=["budget"])

@router.get("")
def list_records():
    return service.list_records()

@router.get("/{record_id}")
def get_record(record_id: int):
    return service.get_record(record_id)

@router.post("", status_code=201)
def create_record(payload: BudgetItem):
    return service.create_record(payload.model_dump(mode="json"))

@router.put("/{record_id}")
def update_record(record_id: int, payload: BudgetItem):
    return service.update_record(record_id, payload.model_dump(mode="json"))

@router.delete("/{record_id}", status_code=204)
def delete_record(record_id: int):
    service.delete_record(record_id)
