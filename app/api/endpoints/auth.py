from fastapi import APIRouter, Depends, HTTPException, status, Header
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import Optional

from app.db.session import get_db
from app.schemas.auth import Token
from app.schemas.user import UserCreate, UserOut
from app.crud.user import get_user_by_email, create_user
from app.core.security import verify_password, create_access_token
from app.core.i18n import get_lang, t
from app.middleware.logging import log_operation

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=UserOut, status_code=201)
def register(
    data: UserCreate,
    db: Session = Depends(get_db),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    if get_user_by_email(db, data.email):
        raise HTTPException(status_code=400, detail=t("email_exists", lang))
    user = create_user(db, data)
    log_operation("REGISTER", user.email, f"New user id={user.id}")
    return user


@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    user = get_user_by_email(db, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=t("invalid_credentials", lang),
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(status_code=400, detail=t("inactive_user", lang))
    token = create_access_token({"sub": str(user.id)})
    log_operation("LOGIN", user.email)
    return {"access_token": token, "token_type": "bearer"}
