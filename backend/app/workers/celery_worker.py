from app.celery_app import celery
from app.database import SessionLocal
from app.models import Document

from datetime import datetime
import time

@celery.task
def process_document(doc_id):
    db = SessionLocal()

    try:
        doc = db.query(Document).filter(Document.id == doc_id).first()

        start_time = datetime.utcnow()

        doc.status = "Processing"
        doc.progress = 10
        db.commit()

        time.sleep(2)

        doc.progress = 60
        db.commit()

        time.sleep(2)

        end_time = datetime.utcnow()

        doc.status = "Completed"
        doc.progress = 100
        doc.completed_at = end_time
        doc.processing_time = str(end_time - start_time)

        doc.result = {
            "title": doc.filename,
            "category": "General",
            "summary": "Processed successfully",
            "keywords": ["file", "processed"]
        }

        db.commit()

    finally:
        db.close()