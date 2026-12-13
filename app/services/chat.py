from sqlalchemy.orm import Session
from app import crud


def build_history(db: Session,
                  conversation_id: int):
    rows = crud.get_messages_by_conversation(
        db, conversation_id)
    return [{"role": m.role,
             "content": m.content}
            for m in rows]
