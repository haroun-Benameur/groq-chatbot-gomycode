from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.ai import LLMServiceError, ask_llm
from app.services.quiz import generate_quiz
from app.services.summarize import summarise_llm
from app.schema.chat import ChatRequest, ChatResponse
from app.schema.quiz import QuizRequest, QuizResponse
from app.schema.summarize import SummariseRequest, SummariseResponse


from app.services.ai import LLMServiceError, ask_llm

router = APIRouter(prefix="/ai", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
	clean = request.message.strip()
	if not clean:
		raise HTTPException(status_code=400, detail="Message cannot be empty.")

	try:
		return ask_llm(clean)
	except LLMServiceError as error:
		raise HTTPException(status_code=503, detail=str(error)) from error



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
    
	