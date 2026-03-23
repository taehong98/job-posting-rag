from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.upload import UploadResponse
from app.services.ingest_service import ingest_uploaded_file


router = APIRouter(tags=["upload"])


@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)) -> UploadResponse:
    if not file.filename:
        raise HTTPException(status_code=400, detail="A file name is required.")

    suffix = file.filename.rsplit(".", maxsplit=1)[-1].lower()
    if suffix not in {"pdf", "txt"}:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported in this MVP.",
        )

    return await ingest_uploaded_file(file)
