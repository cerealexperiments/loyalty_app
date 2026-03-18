from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import get_current_user
from app.core.i18n import get_lang, t
from app.models.user import User
from app.schemas.supplier import SupplierCreate, SupplierUpdate, SupplierOut
from app.crud.supplier import get_supplier, get_suppliers, create_supplier, update_supplier, delete_supplier
from app.middleware.logging import log_operation

router = APIRouter(prefix="/suppliers", tags=["Suppliers"])


@router.get("/", response_model=List[SupplierOut])
def list_suppliers(
    skip: int = 0, limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_suppliers(db, skip=skip, limit=limit)


@router.post("/", response_model=SupplierOut, status_code=201)
def create_sup(
    data: SupplierCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    sup = create_supplier(db, data)
    log_operation("CREATE_SUPPLIER", current_user.email, f"supplier_id={sup.id}")
    return sup


@router.get("/{supplier_id}", response_model=SupplierOut)
def get_sup(
    supplier_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    sup = get_supplier(db, supplier_id)
    if not sup:
        raise HTTPException(status_code=404, detail=t("supplier_not_found", lang))
    return sup


@router.patch("/{supplier_id}", response_model=SupplierOut)
def update_sup(
    supplier_id: int,
    data: SupplierUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    sup = get_supplier(db, supplier_id)
    if not sup:
        raise HTTPException(status_code=404, detail=t("supplier_not_found", lang))
    updated = update_supplier(db, sup, data)
    log_operation("UPDATE_SUPPLIER", current_user.email, f"supplier_id={supplier_id}")
    return updated


@router.delete("/{supplier_id}")
def delete_sup(
    supplier_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    sup = get_supplier(db, supplier_id)
    if not sup:
        raise HTTPException(status_code=404, detail=t("supplier_not_found", lang))
    delete_supplier(db, sup)
    log_operation("DELETE_SUPPLIER", current_user.email, f"supplier_id={supplier_id}")
    return {"detail": t("deleted", lang)}
