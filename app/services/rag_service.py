from __future__ import annotations

from app.core.config import get_settings
from app.core.prompts import SYSTEM_PROMPT, build_user_prompt
from app.schemas.query import QueryRequest, QueryResponse
from app.services.embedding_service import embed_text
from app.services.vector_service import cosine_similarity, load_document_index


def answer_question(payload: QueryRequest) -> QueryResponse:
    if not payload.question.strip():
        raise ValueError("Question must not be empty.")

    index_entries = load_document_index(payload.document_id)
    query_embedding = embed_text(payload.question)

    ranked = sorted(
        index_entries,
        key=lambda entry: cosine_similarity(query_embedding, entry["embedding"]),
        reverse=True,
    )
    top_entries = ranked[: payload.top_k]
    evidence = [entry["text"] for entry in top_entries]
    answer = _generate_answer(payload.question, evidence)

    return QueryResponse(
        document_id=payload.document_id,
        question=payload.question,
        answer=answer,
        evidence=evidence,
    )


def _generate_answer(question: str, evidence: list[str]) -> str:
    settings = get_settings()
    if settings.openai_api_key:
        return _generate_with_openai(question, evidence)
    return _generate_fallback_answer(question, evidence)


def _generate_with_openai(question: str, evidence: list[str]) -> str:
    from openai import OpenAI

    settings = get_settings()
    client = OpenAI(api_key=settings.openai_api_key)
    context = "\n\n".join(
        f"[근거 {index + 1}]\n{text}" for index, text in enumerate(evidence)
    )
    response = client.responses.create(
        model=settings.chat_model,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(question, context)},
        ],
    )
    return response.output_text.strip()


def _generate_fallback_answer(question: str, evidence: list[str]) -> str:
    top_lines = []
    for text in evidence[:3]:
        sentence = text.replace("\n", " ").strip()
        top_lines.append(sentence[:180])

    joined = "\n".join(f"- {line}" for line in top_lines) if top_lines else "- 근거 없음"
    return (
        f"질문: {question}\n\n"
        "핵심 요구 역량\n"
        f"{joined}\n\n"
        "주요 기술 스택\n"
        "- 업로드된 공고에서 반복적으로 등장하는 기술 키워드를 우선 확인하세요.\n\n"
        "포트폴리오에서 강조할 포인트\n"
        "- 검색 근거에 나온 업무, 사용 기술, 문제 해결 경험을 중심으로 프로젝트를 연결하세요.\n\n"
        "근거 요약\n"
        f"{joined}"
    )
