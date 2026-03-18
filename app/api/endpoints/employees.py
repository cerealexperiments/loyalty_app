from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import get_current_user
from app.core.i18n import get_lang, t
from app.models.user import User
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeOut
from app.crud.employee import (
    get_employee, get_employees, get_employees_by_org,
    create_employee, update_employee, delete_employee,
)
from app.middleware.logging import log_operation

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.get("/", response_model=List[EmployeeOut])
def list_employees(
    skip: int = 0,
    limit: int = 100,
    org_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if org_id:
        return get_employees_by_org(db, org_id)
    return get_employees(db, skip=skip, limit=limit)


@router.post("/", response_model=EmployeeOut, status_code=201)
def create_emp(
    data: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    emp = create_employee(db, data)
    log_operation("CREATE_EMPLOYEE", current_user.email, f"employee_id={emp.id}, org_id={emp.organization_id}")
    return emp


@router.get("/{employee_id}", response_model=EmployeeOut)
def get_emp(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    emp = get_employee(db, employee_id)
    if not emp:
        raise HTTPException(status_code=404, detail=t("employee_not_found", lang))
    return emp


@router.patch("/{employee_id}", response_model=EmployeeOut)
def update_emp(
    employee_id: int,
    data: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    emp = get_employee(db, employee_id)
    if not emp:
        raise HTTPException(status_code=404, detail=t("employee_not_found", lang))
    updated = update_employee(db, emp, data)
    log_operation("UPDATE_EMPLOYEE", current_user.email, f"employee_id={employee_id}")
    return updated


@router.delete("/{employee_id}")
def delete_emp(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    accept_language: Optional[str] = Header(default="ru"),
):
    lang = get_lang(accept_language)
    emp = get_employee(db, employee_id)
    if not emp:
        raise HTTPException(status_code=404, detail=t("employee_not_found", lang))
    delete_employee(db, emp)
    log_operation("DELETE_EMPLOYEE", current_user.email, f"employee_id={employee_id}")
    return {"detail": t("deleted", lang)}
