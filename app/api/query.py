from fastapi import APIRouter, HTTPException

from app.schemas.query import QueryRequest, QueryResponse
from app.services.rag_service import answer_question


router = APIRouter(tags=["query"])


@router.post("/query", response_model=QueryResponse)
def query_document(payload: QueryRequest) -> QueryResponse:
    try:
        return answer_question(payload)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
