from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app import crud
from app.schema.conversation import ConversationCreate, ConversationUpdate, ConversationOut
from app.schema.message import MessageOut

router = APIRouter(prefix="/conversations", tags=["conversations"])


@router.post("/", response_model=ConversationOut)
def create_conversation(data: ConversationCreate, db: Session = Depends(get_db)):
    if not crud.get_user(db, data.user_id):
        raise HTTPException(404, "User not found")
    return crud.create_conversation(db, data.title, data.user_id)


@router.get("/", response_model=List[ConversationOut])
def get_conversations(db: Session = Depends(get_db)):
    return crud.get_conversations(db)


@router.get("/{conv_id}", response_model=ConversationOut)
def get_conversation(conv_id: int, db: Session = Depends(get_db)):
    conv = crud.get_conversation(db, conv_id)
    if not conv:
        raise HTTPException(404, "Conversation not found")
    return conv


@router.get("/{conv_id}/messages", response_model=List[MessageOut])
def get_conversation_messages(conv_id: int, db: Session = Depends(get_db)):
    return crud.get_messages_by_conversation(db, conv_id)


@router.put("/{conv_id}", response_model=ConversationOut)
def update_conversation(conv_id: int, data: ConversationUpdate, db: Session = Depends(get_db)):
    conv = crud.get_conversation(db, conv_id)
    if not conv:
        raise HTTPException(404, "Conversation not found")
    return crud.update_conversation(db, conv, data.title)


@router.delete("/{conv_id}")
def delete_conversation(conv_id: int, db: Session = Depends(get_db)):
    conv = crud.get_conversation(db, conv_id)
    if not conv:
        raise HTTPException(404, "Conversation not found")
    crud.delete_conversation(db, conv)
    return {"deleted": True}
