from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import get_current_user
from app.core.i18n import get_lang, t
from app.models.user import User
from app.schemas.loyalty_card import LoyaltyCardCreate, LoyaltyCardUpdate, LoyaltyCardOut
from app.crud.loyalty_card import (
    get_card, get_card_by_number, get_cards,
    create_card, update_card, delete_card,
)
from app.middleware.logging import log_operation

router = APIRouter(prefix="/loyalty-cards", tags=["Loyalty Cards"])


@router.get("/", response_model=List[LoyaltyCardOut])
def list_cards(
    skip: int = 0, limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_cards(db, skip=skip, limit=limit)


@router.post("/", response_model=LoyaltyCardOut, status_code=201)
def create_loyalty_card(
    data: LoyaltyCardCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    if get_card_by_number(db, data.card_number):
        raise HTTPException(status_code=400, detail=t("card_number_exists", lang))
    card = create_card(db, data)
    log_operation("CREATE_CARD", current_user.email, f"card_id={card.id}, number={card.card_number}")
    return card


@router.get("/{card_id}", response_model=LoyaltyCardOut)
def get_loyalty_card(
    card_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    card = get_card(db, card_id)
    if not card:
        raise HTTPException(status_code=404, detail=t("card_not_found", lang))
    return card


@router.patch("/{card_id}", response_model=LoyaltyCardOut)
def update_loyalty_card(
    card_id: int,
    data: LoyaltyCardUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    card = get_card(db, card_id)
    if not card:
        raise HTTPException(status_code=404, detail=t("card_not_found", lang))
    updated = update_card(db, card, data)
    log_operation("UPDATE_CARD", current_user.email, f"card_id={card_id}")
    return updated


@router.delete("/{card_id}")
def delete_loyalty_card(
    card_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    card = get_card(db, card_id)
    if not card:
        raise HTTPException(status_code=404, detail=t("card_not_found", lang))
    delete_card(db, card)
    log_operation("DELETE_CARD", current_user.email, f"card_id={card_id}")
    return {"detail": t("deleted", lang)}
