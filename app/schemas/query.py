from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=5)
    document_id: str
    top_k: int = Field(default=4, ge=1, le=10)


class QueryResponse(BaseModel):
    document_id: str
    question: str
    answer: str
    evidence: list[str]
