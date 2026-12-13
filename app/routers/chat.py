from fastapi import APIRouter, HTTPException
from app import crud
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database import get_db
from pydantic import BaseModel, Field
from app.services.ai import LLMServiceError, ask_llm
from app.services.quiz import generate_quiz
from app.services.summarize import summarise_llm
from app.schema.chat import ChatRequest, ChatResponse
from app.schema.quiz import QuizRequest, QuizResponse
from app.schema.summarize import SummariseRequest, SummariseResponse
from app.services.chat import build_history


from app.services.ai import LLMServiceError, ask_llm

router = APIRouter(prefix="/ai", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    clean = request.message.strip()
    # (vérification du message vide : inchangée)
    conv = crud.get_conversation(
        db, request.conversation_id)
    if not conv:
        raise HTTPException(404,
            "Conversation not found")
    crud.create_message(db, "user", clean, conv.id)
    history = build_history(db, conv.id)

    try:
        result = ask_llm(history=history)
    except LLMServiceError as error:
        raise HTTPException(503,
            str(error)) from error

    crud.create_message(db, "assistant",
        result["answer"], conv.id)

    return {
        "conversation_id": conv.id,
        "answer": result["answer"],
        "model": result["model"],
        "tokens_used": result["tokens_used"],
    }



@router.post("/quiz", response_model=QuizResponse)
def quiz(request: QuizRequest):

    if not request.topic.strip():
        raise HTTPException(
            status_code=400,
            detail="topic cannot be empty"
        )

    if request.num_questions <= 0:
        raise HTTPException(
            status_code=400,
            detail="num_questions must be greater than zero"
        )

    try:
        result = generate_quiz(request)

        return {
            "quiz": result["answer"],
            "model": result["model"],
            "tokens_used": result["tokens_used"],
        }

    except LLMServiceError as e:
        raise HTTPException(
            status_code=503,
            detail=str(e)
        )




@router.post("/summarize", response_model=SummariseResponse)
def summarise(request: SummariseRequest):
    if not request.text.strip():
        raise HTTPException(
            status_code=400,
            detail="text cannot be empty",
        )

    try:
        result = summarise_llm(request)

        return {
            "summary": result["answer"],
            "model": result["model"],
            "tokens_used": result["tokens_used"],
        }

    except LLMServiceError as e:
        raise HTTPException(
            status_code=503,
            detail=str(e),
        )
    
	