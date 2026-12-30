"""Request schema for rsvps."""
from pydantic import BaseModel, Field
from typing import Literal

class RSVP(BaseModel):
    guest_id: int = Field(gt=0)
    status: Literal["pending", "accepted", "declined"]
    note: str = Field(default="", max_length=300)
