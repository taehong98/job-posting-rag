from __future__ import annotations

import json
from pathlib import Path

from app.core.config import get_settings


def save_document_index(document_id: str, entries: list[dict]) -> Path:
    settings = get_settings()
    output_path = settings.vectorstore_dir / f"{document_id}.json"
    output_path.write_text(
        json.dumps(entries, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return output_path


def load_document_index(document_id: str) -> list[dict]:
    settings = get_settings()
    path = settings.vectorstore_dir / f"{document_id}.json"
    if not path.exists():
        raise FileNotFoundError(f"Document index not found for '{document_id}'.")
    return json.loads(path.read_text(encoding="utf-8"))


def cosine_similarity(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))
