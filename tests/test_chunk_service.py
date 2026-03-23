from app.services.chunk_service import chunk_text


def test_chunk_text_returns_chunks() -> None:
    text = "a" * 2000
    chunks = chunk_text(text)
    assert chunks
    assert len(chunks) >= 2
