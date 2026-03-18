from typing import Optional
from pydantic import BaseModel


class TrailerCreate(BaseModel):
    name: str


class TrailerUpdate(BaseModel):
    name: Optional[str] = None


class TrailerOut(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}
