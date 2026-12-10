from pydantic import BaseModel, Field


class QuizRequest(BaseModel):
    topic: str = Field(min_length=2, max_length=200)
    num_questions: int = Field(default=5, ge=1, le=10)


class QuizResponse(BaseModel):
    quiz: str
    model: str
    tokens_used: int