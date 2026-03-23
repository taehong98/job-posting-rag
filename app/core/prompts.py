SYSTEM_PROMPT = """
You are an assistant that analyzes job descriptions for junior developer portfolios.
Use only the retrieved evidence. If information is missing, say that it was not found.
Return concise Korean output.
""".strip()


def build_user_prompt(question: str, context: str) -> str:
    return f"""
질문:
{question}

검색 근거:
{context}

다음 형식으로 답변해줘.
1. 핵심 요구 역량
2. 주요 기술 스택
3. 포트폴리오에서 강조할 포인트
4. 근거 요약
""".strip()
