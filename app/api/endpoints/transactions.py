from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import get_current_user
from app.core.i18n import get_lang, t
from app.models.user import User
from app.schemas.transaction import TransactionCreate, TransactionUpdate, TransactionOut
from app.crud.transaction import (
    get_transaction, get_transaction_by_uid, get_transactions,
    get_transactions_by_card, create_transaction, update_transaction, delete_transaction,
)
from app.middleware.logging import log_operation

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.get("/", response_model=List[TransactionOut])
def list_transactions(
    skip: int = 0,
    limit: int = 100,
    card_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if card_id:
        return get_transactions_by_card(db, card_id)
    return get_transactions(db, skip=skip, limit=limit)


@router.post("/", response_model=TransactionOut, status_code=201)
def create_tx(
    data: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    if get_transaction_by_uid(db, data.transaction_uid):
        raise HTTPException(status_code=400, detail=f"Transaction with uid '{data.transaction_uid}' already exists")
    tx = create_transaction(db, data)
    log_operation("CREATE_TRANSACTION", current_user.email, f"tx_id={tx.id}, uid={tx.transaction_uid}")
    return tx


@router.get("/{transaction_id}", response_model=TransactionOut)
def get_tx(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    tx = get_transaction(db, transaction_id)
    if not tx:
        raise HTTPException(status_code=404, detail=t("transaction_not_found", lang))
    return tx


@router.patch("/{transaction_id}", response_model=TransactionOut)
def update_tx(
    transaction_id: int,
    data: TransactionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    tx = get_transaction(db, transaction_id)
    if not tx:
        raise HTTPException(status_code=404, detail=t("transaction_not_found", lang))
    updated = update_transaction(db, tx, data)
    log_operation("UPDATE_TRANSACTION", current_user.email, f"tx_id={transaction_id}")
    return updated


@router.delete("/{transaction_id}")
def delete_tx(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    tx = get_transaction(db, transaction_id)
    if not tx:
        raise HTTPException(status_code=404, detail=t("transaction_not_found", lang))
    delete_transaction(db, tx)
    log_operation("DELETE_TRANSACTION", current_user.email, f"tx_id={transaction_id}")
    return {"detail": t("deleted", lang)}
