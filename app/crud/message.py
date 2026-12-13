from sqlalchemy.orm import Session
from app.models.message import Message


def create_message(db: Session, role: str, content: str, conversation_id: int) -> Message:
    msg = Message(role=role, content=content, conversation_id=conversation_id)
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg


def get_messages(db: Session):
    return db.query(Message).all()


def get_message(db: Session, msg_id: int):
    return db.query(Message).filter(Message.id == msg_id).first()


def get_messages_by_conversation(db: Session, conversation_id: int):
    return db.query(Message).filter(Message.conversation_id == conversation_id).order_by(Message.id).all()


def update_message(db: Session, msg: Message, role: str = None, content: str = None) -> Message:
    if role:
        msg.role = role
    if content:
        msg.content = content
    db.commit()
    db.refresh(msg)
    return msg


def delete_message(db: Session, msg: Message):
    db.delete(msg)
    db.commit()
