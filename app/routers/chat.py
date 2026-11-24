from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.ai import LLMServiceError, ask_llm

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
	message: str = Field(..., min_length=1, max_length=2000)


class ChatResponse(BaseModel):
	answer: str
	model: str
	tokens_used: int


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):
	clean = request.message.strip()
	if not clean:
		raise HTTPException(status_code=400, detail="Message cannot be empty.")

	try:
		return ask_llm(clean)
	except LLMServiceError as error:
		raise HTTPException(status_code=503, detail=str(error)) from error
