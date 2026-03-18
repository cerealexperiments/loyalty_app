from decimal import Decimal
from typing import Optional
from pydantic import BaseModel


class SupplierCreate(BaseModel):
    name: str
    contract_number: Optional[str] = None
    discount: Optional[Decimal] = None


class SupplierUpdate(BaseModel):
    name: Optional[str] = None
    contract_number: Optional[str] = None
    discount: Optional[Decimal] = None


class SupplierOut(BaseModel):
    id: int
    name: str
    contract_number: Optional[str]
    discount: Optional[Decimal]

    model_config = {"from_attributes": True}
