from __future__ import annotations

import json
import uuid

from fastapi import UploadFile

from app.schemas.upload import UploadResponse
from app.services.chunk_service import chunk_text
from app.services.embedding_service import embed_texts
from app.services.parser_service import extract_text
from app.services.vector_service import save_document_index
from app.utils.text_cleaner import clean_text
from app.core.config import get_settings


async def ingest_uploaded_file(file: UploadFile) -> UploadResponse:
    settings = get_settings()
    content = await file.read()
    document_id = uuid.uuid4().hex[:12]

    raw_path = settings.raw_dir / f"{document_id}_{file.filename}"
    raw_path.write_bytes(content)

    extracted = extract_text(file.filename, content)
    cleaned = clean_text(extracted)
    chunks = chunk_text(cleaned)
    embeddings = embed_texts(chunks)

    processed_path = settings.processed_dir / f"{document_id}.json"
    processed_payload = {
        "document_id": document_id,
        "filename": file.filename,
        "content_type": file.content_type,
        "clean_text": cleaned,
    }
    processed_path.write_text(
        json.dumps(processed_payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    entries = []
    for index, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        entries.append(
            {
                "document_id": document_id,
                "filename": file.filename,
                "chunk_index": index,
                "text": chunk,
                "embedding": embedding,
            }
        )
    save_document_index(document_id, entries)

    return UploadResponse(
        document_id=document_id,
        filename=file.filename,
        content_type=file.content_type or "application/octet-stream",
        chunk_count=len(chunks),
        preview=cleaned[:300],
    )
