import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from app.db.session import Base


class UserRole(str, enum.Enum):
    admin = "Администратор"
    moderator = "Модератор"
    user = "Пользователь"


class UserStatus(str, enum.Enum):
    legal = "Юридическое лицо"
    physical = "Физическое лицо"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    inn = Column(String, unique=True, nullable=True, index=True)
    full_name = Column(String, nullable=True)
    email = Column(String, unique=True, nullable=False, index=True)
    role = Column(Enum(UserRole), nullable=False, default=UserRole.user)
    phone = Column(String, nullable=True)
    status = Column(Enum(UserStatus), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow(), nullable=False)
