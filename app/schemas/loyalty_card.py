from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel
from app.models.loyalty_card import CardStatus


class LoyaltyCardCreate(BaseModel):
    supplier_id: int
    organization_id: Optional[int] = None
    card_number: str
    balance: Decimal = Decimal("0")
    status: CardStatus = CardStatus.active


class LoyaltyCardUpdate(BaseModel):
    organization_id: Optional[int] = None
    balance: Optional[Decimal] = None
    status: Optional[CardStatus] = None
    assigned_at: Optional[datetime] = None


class LoyaltyCardOut(BaseModel):
    id: int
    supplier_id: int
    organization_id: Optional[int]
    card_number: str
    balance: Decimal
    status: CardStatus
    created_at: datetime
    assigned_at: Optional[datetime]

    model_config = {"from_attributes": True}
