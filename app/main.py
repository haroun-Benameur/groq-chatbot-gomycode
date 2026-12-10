from fastapi import FastAPI,Depends
from app.database import get_db
from app.routers import chat, explain, user, conversation, message
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.database import Base, engine


# creer les tables
Base.metadata.create_all(bind=engine)


app = FastAPI(title="AI Learning Backend")
app.include_router(chat.router)
app.include_router(explain.router)
app.include_router(user.router)
app.include_router(conversation.router)
app.include_router(message.router)


@app.get("/health")
def health():
	return {"status": "ok"}



@app.get("/health/db")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"database": "ok"}