
from pydantic import BaseModel, Field


class SummariseRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=20,
        max_length=200
    )

    max_bullets: int = Field(
        default=5,
        ge=1,
        le=15
    )


class SummariseResponse(BaseModel):
    summary: str
    model: str
    tokens_used: int