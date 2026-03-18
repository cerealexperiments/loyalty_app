from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from app.db.session import Base


class Organization(Base):
    __tablename__ = "organizations"

    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String, nullable=False)
    inn = Column(String, unique=True, nullable=False, index=True)
    contact_phone = Column(String, nullable=True)
    contact_person = Column(String, nullable=True)
    discount = Column(Numeric(5, 2), nullable=False, default=1.0)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow(), nullable=False)

    owner = relationship("User", foreign_keys=[owner_id])
    employees = relationship("Employee", back_populates="organization")
    loyalty_cards = relationship("LoyaltyCard", back_populates="organization")
