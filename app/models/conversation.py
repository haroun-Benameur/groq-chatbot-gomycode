from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base 

class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    user_id = Column(Integer,
        ForeignKey("users.id"),
        nullable=False)

    user = relationship(
        "User", back_populates="conversations")
    
    messages = relationship(
        "Message", back_populates="conversation",
        order_by="Message.id")