from typing import List, Optional
from sqlalchemy.orm import Session

from app.models.trailer import Trailer
from app.schemas.trailer import TrailerCreate, TrailerUpdate


def get_trailer(db: Session, trailer_id: int) -> Optional[Trailer]:
    return db.query(Trailer).filter(Trailer.id == trailer_id).first()


def get_trailers(db: Session, skip: int = 0, limit: int = 100) -> List[Trailer]:
    return db.query(Trailer).offset(skip).limit(limit).all()


def create_trailer(db: Session, data: TrailerCreate) -> Trailer:
    trailer = Trailer(**data.model_dump())
    db.add(trailer)
    db.commit()
    db.refresh(trailer)
    return trailer


def update_trailer(db: Session, trailer: Trailer, data: TrailerUpdate) -> Trailer:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(trailer, field, value)
    db.commit()
    db.refresh(trailer)
    return trailer


def delete_trailer(db: Session, trailer: Trailer) -> None:
    db.delete(trailer)
    db.commit()
