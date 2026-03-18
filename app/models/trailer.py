from sqlalchemy import Column, Integer, String
from app.db.session import Base


class Trailer(Base):
    __tablename__ = "trailers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
