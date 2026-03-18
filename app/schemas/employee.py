from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class EmployeeCreate(BaseModel):
    organization_id: int
    user_id: int
    card_id: Optional[int] = None


class EmployeeUpdate(BaseModel):
    card_id: Optional[int] = None


class EmployeeOut(BaseModel):
    id: int
    organization_id: int
    user_id: int
    card_id: Optional[int]
    created_at: datetime

    model_config = {"from_attributes": True}
