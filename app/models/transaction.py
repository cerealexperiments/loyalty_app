import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Numeric, Enum
from sqlalchemy.orm import relationship
from app.db.session import Base


class TransactionStatus(str, enum.Enum):
    pending = "В обработке"
    completed = "Завершена"
    cancelled = "Отменена"


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    transaction_uid = Column(String, unique=True, nullable=False, index=True)
    card_id = Column(Integer, ForeignKey("loyalty_cards.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    volume = Column(Numeric(12, 3), nullable=True)
    cost = Column(Numeric(12, 2), nullable=True)
    amount = Column(Numeric(12, 2), nullable=True)
    status = Column(Enum(TransactionStatus), nullable=False, default=TransactionStatus.pending)
    supplier_transaction_id = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow(), nullable=False)
    completed_at = Column(DateTime, nullable=True)

    card = relationship("LoyaltyCard", back_populates="transactions")
    user = relationship("User", foreign_keys=[user_id])
