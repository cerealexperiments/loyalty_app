from sqlalchemy import Column, Integer, String, Numeric
from sqlalchemy.orm import relationship
from app.db.session import Base


class Supplier(Base):
    __tablename__ = "suppliers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    contract_number = Column(String, nullable=True)
    discount = Column(Numeric(5, 2), nullable=True)

    loyalty_cards = relationship("LoyaltyCard", back_populates="supplier")
