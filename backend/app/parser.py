
import io
import fitz
from docx import Document


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract text from a PDF resume."""
    text = []

    with fitz.open(stream=file_bytes, filetype="pdf") as pdf:
        for page in pdf:
            text.append(page.get_text())

    return "\n".join(text).strip()


def extract_text_from_docx(file_bytes: bytes) -> str:
    """Extract text from a DOCX resume."""
    document = Document(io.BytesIO(file_bytes))

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    return "\n".join(paragraphs).strip()


def extract_resume_text(filename: str, file_bytes: bytes) -> str:
    """Extract text based on the uploaded file extension."""

    filename = filename.lower()

    if filename.endswith(".pdf"):
        text = extract_text_from_pdf(file_bytes)

    elif filename.endswith(".docx"):
        text = extract_text_from_docx(file_bytes)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")

    if not text:
        raise ValueError("No readable text found in the uploaded resume.")

    return text
