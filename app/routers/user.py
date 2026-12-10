from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app import crud
from app.schema.user import UserCreate, UserUpdate, UserOut
from app.schema.conversation import ConversationOut

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserOut)
def create_user(data: UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, data.email, data.password_hash)


@router.get("/", response_model=List[UserOut])
def get_users(db: Session = Depends(get_db)):
    return crud.get_users(db)


@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(404, "User not found")
    return user


@router.put("/{user_id}", response_model=UserOut)
def update_user(user_id: int, data: UserUpdate, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(404, "User not found")
    return crud.update_user(db, user, data.email, data.password_hash)


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(404, "User not found")
    crud.delete_user(db, user)
    return {"deleted": True}


@router.get("/{user_id}/conversations", response_model=List[ConversationOut])
def get_user_conversations(user_id: int, db: Session = Depends(get_db)):
    return crud.get_conversations_by_user(db, user_id)
