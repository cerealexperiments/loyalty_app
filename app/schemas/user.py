from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr
from app.models.user import UserRole, UserStatus


class UserCreate(BaseModel):
    inn: Optional[str] = None
    full_name: Optional[str] = None
    email: EmailStr
    password: str
    role: UserRole = UserRole.user
    phone: Optional[str] = None
    status: Optional[UserStatus] = None


class UserUpdate(BaseModel):
    inn: Optional[str] = None
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    role: Optional[UserRole] = None
    phone: Optional[str] = None
    status: Optional[UserStatus] = None
    is_active: Optional[bool] = None


class UserOut(BaseModel):
    id: int
    inn: Optional[str]
    full_name: Optional[str]
    email: str
    role: UserRole
    phone: Optional[str]
    status: Optional[UserStatus]
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}
