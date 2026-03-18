from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel


class OrganizationCreate(BaseModel):
    name: str
    inn: str
    contact_phone: Optional[str] = None
    contact_person: Optional[str] = None
    discount: Decimal = Decimal("1.0")


class OrganizationUpdate(BaseModel):
    name: Optional[str] = None
    contact_phone: Optional[str] = None
    contact_person: Optional[str] = None
    discount: Optional[Decimal] = None
    is_active: Optional[bool] = None


class OrganizationOut(BaseModel):
    id: int
    owner_id: int
    name: str
    inn: str
    contact_phone: Optional[str]
    contact_person: Optional[str]
    discount: Decimal
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}
