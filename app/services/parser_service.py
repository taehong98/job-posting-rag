from io import BytesIO

from pypdf import PdfReader


def extract_text(filename: str, content: bytes) -> str:
    suffix = filename.rsplit(".", maxsplit=1)[-1].lower()
    if suffix == "txt":
        return content.decode("utf-8", errors="ignore")
    if suffix == "pdf":
        return _extract_pdf_text(content)
    raise ValueError(f"Unsupported file type: {suffix}")


def _extract_pdf_text(content: bytes) -> str:
    reader = PdfReader(BytesIO(content))
    texts = [(page.extract_text() or "").strip() for page in reader.pages]
    return "\n".join(text for text in texts if text)
