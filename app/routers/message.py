from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app import crud
from app.schema.message import MessageCreate, MessageUpdate, MessageOut

router = APIRouter(prefix="/messages", tags=["messages"])


@router.post("/", response_model=MessageOut)
def create_message(data: MessageCreate, db: Session = Depends(get_db)):
    if not crud.get_conversation(db, data.conversation_id):
        raise HTTPException(404, "Conversation not found")
    return crud.create_message(db, data.role, data.content, data.conversation_id)


@router.get("/", response_model=List[MessageOut])
def get_messages(db: Session = Depends(get_db)):
    return crud.get_messages(db)


@router.get("/{msg_id}", response_model=MessageOut)
def get_message(msg_id: int, db: Session = Depends(get_db)):
    msg = crud.get_message(db, msg_id)
    if not msg:
        raise HTTPException(404, "Message not found")
    return msg


@router.put("/{msg_id}", response_model=MessageOut)
def update_message(msg_id: int, data: MessageUpdate, db: Session = Depends(get_db)):
    msg = crud.get_message(db, msg_id)
    if not msg:
        raise HTTPException(404, "Message not found")
    return crud.update_message(db, msg, data.role, data.content)


@router.delete("/{msg_id}")
def delete_message(msg_id: int, db: Session = Depends(get_db)):
    msg = crud.get_message(db, msg_id)
    if not msg:
        raise HTTPException(404, "Message not found")
    crud.delete_message(db, msg)
    return {"deleted": True}
