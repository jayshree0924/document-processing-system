from fastapi import APIRouter, UploadFile
from typing import List
from app.database import SessionLocal
from app.models import Document
from app.workers.celery_worker import process_document

router = APIRouter()

@router.post("/upload")
async def upload(files: List[UploadFile]):
    db = SessionLocal()

    try:
        response = []

        for file in files:
            content = await file.read()

            doc = Document(
                filename=file.filename,
                file_size=len(content)   # ✅ file size
                # created_at auto saved
            )

            db.add(doc)
            db.commit()
            db.refresh(doc)

            process_document.delay(doc.id)

            response.append({"id": doc.id})

        return response

    finally:
        db.close()