from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.db.session import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    card_id = Column(Integer, ForeignKey("loyalty_cards.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow(), nullable=False)

    organization = relationship("Organization", back_populates="employees")
    user = relationship("User", foreign_keys=[user_id])
    card = relationship("LoyaltyCard", back_populates="employees")
