from app.core.config import get_settings


def chunk_text(text: str) -> list[str]:
    settings = get_settings()
    normalized = text.strip()
    if not normalized:
        return []

    step = max(settings.chunk_size - settings.chunk_overlap, 1)
    chunks: list[str] = []
    start = 0
    while start < len(normalized):
        end = start + settings.chunk_size
        chunk = normalized[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += step
    return chunks
