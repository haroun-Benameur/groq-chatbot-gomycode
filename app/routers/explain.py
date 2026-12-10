
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.ai import ask_llm, LLMServiceError


router = APIRouter(
    prefix="/explain",
    tags=["Explain"]
)


# Modèle de la requête
class ExplainRequest(BaseModel):
    concept: str = Field(
        ...,
        min_length=2,
        max_length=100
    )


EXPLAIN_SYSTEM_PROMPT = """
You are a computer science teacher.
Explain the given concept to a complete beginner.
Use exactly 3 simple sentences and include one example.
Avoid complicated technical vocabulary.
"""


@router.post("/")
def explain_concept(request: ExplainRequest):

    try:
        result = ask_llm(
            request.concept,
            system_prompt=EXPLAIN_SYSTEM_PROMPT
        )

        return {
            "explanation": result["answer"],
            "model": result["model"],
            "tokens_used": result["tokens_used"]
        }

    except LLMServiceError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )
