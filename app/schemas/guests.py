"""Request schema for guests."""
from pydantic import BaseModel, Field
from typing import Literal

class Guest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(default="", max_length=150)
    phone: str = Field(default="", max_length=30)
    side: Literal["bride", "groom", "both"]
    meal: Literal["vegetarian", "vegan", "non-vegetarian"]
