from typing import List, Optional
from sqlalchemy.orm import Session

from app.models.loyalty_card import LoyaltyCard
from app.schemas.loyalty_card import LoyaltyCardCreate, LoyaltyCardUpdate


def get_card(db: Session, card_id: int) -> Optional[LoyaltyCard]:
    return db.query(LoyaltyCard).filter(LoyaltyCard.id == card_id).first()


def get_card_by_number(db: Session, card_number: str) -> Optional[LoyaltyCard]:
    return db.query(LoyaltyCard).filter(LoyaltyCard.card_number == card_number).first()


def get_cards(db: Session, skip: int = 0, limit: int = 100) -> List[LoyaltyCard]:
    return db.query(LoyaltyCard).offset(skip).limit(limit).all()


def create_card(db: Session, data: LoyaltyCardCreate) -> LoyaltyCard:
    card = LoyaltyCard(**data.model_dump())
    db.add(card)
    db.commit()
    db.refresh(card)
    return card


def update_card(db: Session, card: LoyaltyCard, data: LoyaltyCardUpdate) -> LoyaltyCard:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(card, field, value)
    db.commit()
    db.refresh(card)
    return card


def delete_card(db: Session, card: LoyaltyCard) -> None:
    db.delete(card)
    db.commit()
