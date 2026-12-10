from pydantic import BaseModel
from typing import Optional


class MessageCreate(BaseModel):
    role: str
    content: str
    conversation_id: int

class MessageUpdate(BaseModel):
    role: Optional[str] = None
    content: Optional[str] = None

class MessageOut(BaseModel):
    id: int
    role: Optional[str]
    content: Optional[str]
    conversation_id: int

    class Config:
        from_attributes = True
