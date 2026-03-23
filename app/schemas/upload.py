from pydantic import BaseModel


class UploadResponse(BaseModel):
    document_id: str
    filename: str
    content_type: str
    chunk_count: int
    preview: str
