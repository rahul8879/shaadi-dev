"""Request schema for budget."""
from pydantic import BaseModel, Field
from typing import Literal

class BudgetItem(BaseModel):
    item: str = Field(min_length=1, max_length=100)
    category: str = Field(min_length=1, max_length=80)
    planned: float = Field(ge=0, allow_inf_nan=False)
    actual: float = Field(ge=0, allow_inf_nan=False)
