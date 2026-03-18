from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import get_current_user
from app.core.i18n import get_lang, t
from app.models.user import User
from app.schemas.trailer import TrailerCreate, TrailerUpdate, TrailerOut
from app.crud.trailer import get_trailer, get_trailers, create_trailer, update_trailer, delete_trailer
from app.middleware.logging import log_operation

router = APIRouter(prefix="/trailers", tags=["Trailers"])


@router.get("/", response_model=List[TrailerOut])
def list_trailers(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_trailers(db, skip=skip, limit=limit)


@router.post("/", response_model=TrailerOut, status_code=201)
def create_trl(
    data: TrailerCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    trailer = create_trailer(db, data)
    log_operation("CREATE_TRAILER", current_user.email, f"trailer_id={trailer.id}")
    return trailer


@router.get("/{trailer_id}", response_model=TrailerOut)
def get_trl(
    trailer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    trailer = get_trailer(db, trailer_id)
    if not trailer:
        raise HTTPException(status_code=404, detail=t("trailer_not_found", lang))
    return trailer


@router.patch("/{trailer_id}", response_model=TrailerOut)
def update_trl(
    trailer_id: int,
    data: TrailerUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    trailer = get_trailer(db, trailer_id)
    if not trailer:
        raise HTTPException(status_code=404, detail=t("trailer_not_found", lang))
    updated = update_trailer(db, trailer, data)
    log_operation("UPDATE_TRAILER", current_user.email, f"trailer_id={trailer_id}")
    return updated


@router.delete("/{trailer_id}")
def delete_trl(
    trailer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    trailer = get_trailer(db, trailer_id)
    if not trailer:
        raise HTTPException(status_code=404, detail=t("trailer_not_found", lang))
    delete_trailer(db, trailer)
    log_operation("DELETE_TRAILER", current_user.email, f"trailer_id={trailer_id}")
    return {"detail": t("deleted", lang)}
