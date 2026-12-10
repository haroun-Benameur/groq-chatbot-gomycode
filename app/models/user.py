from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String,
        unique=True, nullable=False)
    password_hash = Column(String,
        nullable=False)

    conversations = relationship(
        "Conversation", back_populates="user")