from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel
from app.models.transaction import TransactionStatus


class TransactionCreate(BaseModel):
    transaction_uid: str
    card_id: int
    user_id: int
    volume: Optional[Decimal] = None
    cost: Optional[Decimal] = None
    amount: Optional[Decimal] = None
    supplier_transaction_id: Optional[str] = None


class TransactionUpdate(BaseModel):
    status: Optional[TransactionStatus] = None
    completed_at: Optional[datetime] = None
    volume: Optional[Decimal] = None
    cost: Optional[Decimal] = None
    amount: Optional[Decimal] = None


class TransactionOut(BaseModel):
    id: int
    transaction_uid: str
    card_id: int
    user_id: int
    volume: Optional[Decimal]
    cost: Optional[Decimal]
    amount: Optional[Decimal]
    status: TransactionStatus
    supplier_transaction_id: Optional[str]
    created_at: datetime
    completed_at: Optional[datetime]

    model_config = {"from_attributes": True}
