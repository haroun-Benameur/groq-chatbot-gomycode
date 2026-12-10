from pydantic import BaseModel
from typing import Optional


class ConversationCreate(BaseModel):
    title: str
    user_id: int

class ConversationUpdate(BaseModel):
    title: Optional[str] = None

class ConversationOut(BaseModel):
    id: int
    title: Optional[str]
    user_id: int

    class Config:
        from_attributes = True
