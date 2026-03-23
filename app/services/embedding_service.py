from __future__ import annotations

import hashlib
import math
from typing import Iterable

from app.core.config import get_settings


def embed_texts(texts: Iterable[str]) -> list[list[float]]:
    settings = get_settings()
    text_list = list(texts)
    if not text_list:
        return []

    if settings.openai_api_key:
        return _embed_with_openai(text_list)
    return [_embed_locally(text) for text in text_list]


def embed_text(text: str) -> list[float]:
    return embed_texts([text])[0]


def _embed_with_openai(texts: list[str]) -> list[list[float]]:
    from openai import OpenAI

    settings = get_settings()
    client = OpenAI(api_key=settings.openai_api_key)
    response = client.embeddings.create(
        model=settings.embedding_model,
        input=texts,
    )
    return [item.embedding for item in response.data]


def _embed_locally(text: str) -> list[float]:
    settings = get_settings()
    vector = [0.0] * settings.embedding_size
    for token in text.lower().split():
        digest = hashlib.md5(token.encode("utf-8")).hexdigest()
        index = int(digest, 16) % settings.embedding_size
        vector[index] += 1.0

    norm = math.sqrt(sum(value * value for value in vector))
    if norm == 0:
        return vector
    return [value / norm for value in vector]
