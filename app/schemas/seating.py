"""Request schema for seating."""
from pydantic import BaseModel, Field
from typing import Literal

class SeatAssignment(BaseModel):
    guest_id: int = Field(gt=0)
    table_number: int = Field(ge=1, le=12)
