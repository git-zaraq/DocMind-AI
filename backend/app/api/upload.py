from pathlib import Path
import shutil

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.chunk_service import ChunkService
from app.services.embedding_service import EmbeddingService
from app.services.pdf_service import PDFService
from app.services.vector_service import VectorService

router = APIRouter(prefix="/api/v1", tags=["Upload"])

UPLOAD_DIR = Path("app/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = PDFService.extract_text(str(file_path))
    chunks = ChunkService.split_text(text)
    embeddings = EmbeddingService.generate_embeddings(chunks)

    VectorService.store(chunks, embeddings)

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "message": "PDF uploaded successfully.",
        "pages_text_length": len(text),
        "characters": len(text),
        "chunks": len(chunks),
        "first_chunk": chunks[0] if chunks else None,
        "preview": text[:500],
        "embeddings_created": len(embeddings),
        "status": "Stored successfully"
    }