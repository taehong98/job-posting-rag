from fastapi import FastAPI

from app.api.query import router as query_router
from app.api.upload import router as upload_router


app = FastAPI(
    title="Job RAG Portfolio",
    description="A lightweight RAG service for analyzing job descriptions.",
    version="0.1.0",
)

app.include_router(upload_router, prefix="/api")
app.include_router(query_router, prefix="/api")


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "message": "Job RAG Portfolio API is running.",
        "docs": "/docs",
    }
