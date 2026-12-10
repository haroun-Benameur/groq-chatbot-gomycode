from pydantic import BaseModel
from typing import Optional


class UserCreate(BaseModel):
    email: str
    password_hash: str

class UserUpdate(BaseModel):
    email: Optional[str] = None
    password_hash: Optional[str] = None

class UserOut(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True
