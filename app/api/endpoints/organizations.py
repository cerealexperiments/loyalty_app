from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import get_current_user
from app.core.i18n import get_lang, t
from app.models.user import User, UserStatus
from app.schemas.organization import OrganizationCreate, OrganizationUpdate, OrganizationOut
from app.crud.organization import (
    get_organization, get_organization_by_inn, get_organizations,
    create_organization, update_organization, delete_organization,
)
from app.crud.user import get_user
from app.middleware.logging import log_operation

router = APIRouter(prefix="/organizations", tags=["Organizations"])


@router.get("/", response_model=List[OrganizationOut])
def list_organizations(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_organizations(db, skip=skip, limit=limit)


@router.post("/", response_model=OrganizationOut, status_code=201)
def create_org(
    data: OrganizationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    if current_user.status != UserStatus.legal:
        raise HTTPException(status_code=400, detail=t("owner_must_be_legal", lang))
    if get_organization_by_inn(db, data.inn):
        raise HTTPException(status_code=400, detail=t("inn_exists", lang))
    org = create_organization(db, data, owner_id=current_user.id)
    log_operation("CREATE_ORG", current_user.email, f"org_id={org.id}, inn={org.inn}")
    return org


@router.get("/{org_id}", response_model=OrganizationOut)
def get_org(
    org_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    org = get_organization(db, org_id)
    if not org:
        raise HTTPException(status_code=404, detail=t("organization_not_found", lang))
    return org


@router.patch("/{org_id}", response_model=OrganizationOut)
def update_org(
    org_id: int,
    data: OrganizationUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    org = get_organization(db, org_id)
    if not org:
        raise HTTPException(status_code=404, detail=t("organization_not_found", lang))
    updated = update_organization(db, org, data)
    log_operation("UPDATE_ORG", current_user.email, f"org_id={org_id}")
    return updated


@router.delete("/{org_id}")
def delete_org(
    org_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    org = get_organization(db, org_id)
    if not org:
        raise HTTPException(status_code=404, detail=t("organization_not_found", lang))
    delete_organization(db, org)
    log_operation("DELETE_ORG", current_user.email, f"org_id={org_id}")
    return {"detail": t("deleted", lang)}
