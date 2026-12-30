"""Request schema for vendors."""
from pydantic import BaseModel, Field
from typing import Literal

class Vendor(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    category: str = Field(min_length=1, max_length=80)
    quote: float = Field(ge=0, allow_inf_nan=False)
    contact: str = Field(default="", max_length=150)
    status: Literal["shortlisted", "booked", "cancelled"]
