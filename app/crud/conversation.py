from sqlalchemy.orm import Session
from app.models.conversation import Conversation
from app.models.message import Message


def create_conversation(db: Session, title: str, user_id: int) -> Conversation:
    conv = Conversation(title=title, user_id=user_id)
    db.add(conv)
    db.commit()
    db.refresh(conv)
    return conv


def get_conversations(db: Session):
    return db.query(Conversation).all()


def get_conversation(db: Session, conv_id: int):
    return db.query(Conversation).filter(Conversation.id == conv_id).first()


def get_conversations_by_user(db: Session, user_id: int):
    return db.query(Conversation).filter(Conversation.user_id == user_id).all()


def update_conversation(db: Session, conv: Conversation, title: str = None) -> Conversation:
    if title:
        conv.title = title
    db.commit()
    db.refresh(conv)
    return conv


def delete_conversation(db: Session, conv: Conversation):
    # supprimer d'abord les messages liés
    db.query(Message).filter(Message.conversation_id == conv.id).delete()
    db.delete(conv)
    db.commit()
