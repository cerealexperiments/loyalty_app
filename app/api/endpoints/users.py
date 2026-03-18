from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import get_current_user
from app.core.i18n import get_lang, t
from app.models.user import User
from app.schemas.user import UserOut, UserUpdate
from app.crud.user import get_user, get_users, update_user, delete_user
from app.middleware.logging import log_operation

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=List[UserOut])
def list_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_users(db, skip=skip, limit=limit)


@router.get("/me", response_model=UserOut)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user


@router.get("/{user_id}", response_model=UserOut)
def get_user_by_id(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail=t("user_not_found", lang))
    return user


@router.patch("/{user_id}", response_model=UserOut)
def update_user_by_id(
    user_id: int,
    data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail=t("user_not_found", lang))
    updated = update_user(db, user, data)
    log_operation("UPDATE_USER", current_user.email, f"user_id={user_id}")
    return updated


@router.delete("/{user_id}")
def delete_user_by_id(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail=t("user_not_found", lang))
    delete_user(db, user)
    log_operation("DELETE_USER", current_user.email, f"user_id={user_id}")
    return {"detail": t("deleted", lang)}
