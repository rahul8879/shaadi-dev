from fastapi import APIRouter
from app.services.dashboard import overview

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])

@router.get("")
def get_dashboard():
    return overview()
