import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Numeric, Enum
from sqlalchemy.orm import relationship
from app.db.session import Base


class CardStatus(str, enum.Enum):
    active = "Активна"
    inactive = "Неактивна"
    blocked = "Заблокирована"


class LoyaltyCard(Base):
    __tablename__ = "loyalty_cards"

    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), nullable=False)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=True)
    card_number = Column(String, unique=True, nullable=False, index=True)
    balance = Column(Numeric(12, 2), nullable=False, default=0)
    status = Column(Enum(CardStatus), nullable=False, default=CardStatus.active)
    created_at = Column(DateTime, default=datetime.utcnow(), nullable=False)
    assigned_at = Column(DateTime, nullable=True)

    supplier = relationship("Supplier", back_populates="loyalty_cards")
    organization = relationship("Organization", back_populates="loyalty_cards")
    transactions = relationship("Transaction", back_populates="card")
    employees = relationship("Employee", back_populates="card")
