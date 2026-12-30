"""Request schema for events."""
from pydantic import BaseModel, Field
from typing import Literal
from datetime import date, time

class Event(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    event_date: date
    event_time: time
    venue: str = Field(min_length=1, max_length=150)
    status: Literal["planned", "completed", "cancelled"]
