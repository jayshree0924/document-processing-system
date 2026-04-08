from fastapi import APIRouter
from app.database import SessionLocal
from app.models import Document
from app.workers.celery_worker import process_document
from fastapi.responses import JSONResponse, StreamingResponse
import io
import csv

router = APIRouter()

from fastapi import Body

import os
import json
import csv

EXPORT_FOLDER = "exports"
os.makedirs(EXPORT_FOLDER, exist_ok=True)

@router.post("/finalize/{id}")
def finalize(id: int):
    db = SessionLocal()

    try:
        doc = db.query(Document).filter(Document.id == id).first()

        doc.is_finalized = "Yes"
        db.commit()

        json_path = f"{EXPORT_FOLDER}/{doc.filename}.json"
        with open(json_path, "w") as f:
            json.dump(doc.result, f, indent=4)

        csv_path = f"{EXPORT_FOLDER}/{doc.filename}.csv"
        with open(csv_path, "w", newline="") as f:
            writer = csv.writer(f)
            for key, value in doc.result.items():
                writer.writerow([key, value])

        return {
            "message": "Finalized",
            "json_file": json_path,
            "csv_file": csv_path
        }

    finally:
        db.close()


@router.put("/update/{id}")
def update_doc(id: int, data: dict = Body(...)):
    db = SessionLocal()
    try:
        doc = db.query(Document).filter(Document.id == id).first()
        doc.result = data
        db.commit()
        return {"message": "Updated"}
    finally:
        db.close()
        
        
@router.get("/jobs/{id}")
def get_job(id: int):
    db = SessionLocal()
    try:
        doc = db.query(Document).filter(Document.id == id).first()
        return {
            "id": doc.id,
            "filename": doc.filename,
            "status": doc.status,
            "progress": doc.progress,
            "result": doc.result
        }
    finally:
        db.close()

@router.get("/jobs")
def list_jobs():
    db = SessionLocal()
    try:
        docs = db.query(Document).all()

        return [
            {
                "id": d.id,
                "filename": d.filename,
                "status": d.status,
                "progress": d.progress,
                "result": d.result
            }
            for d in docs
        ]
    finally:
        db.close()

from fastapi import Body

@router.put("/update/{id}")
def update_doc(id: int, data: dict = Body(...)):
    db = SessionLocal()
    try:
        doc = db.query(Document).filter(Document.id == id).first()
        doc.result = data
        db.commit()
        return {"message": "Updated"}
    finally:
        db.close()

@router.post("/finalize/{id}")
def finalize(id: int):
    db = SessionLocal()
    try:
        doc = db.query(Document).filter(Document.id == id).first()

        if doc.result:
            doc.result["status"] = "finalized"
            db.commit()

        return {"message": "Finalized"}
    finally:
        db.close()

@router.get("/export/json/{id}")
def export_json(id: int):
    db = SessionLocal()
    try:
        doc = db.query(Document).filter(Document.id == id).first()
        return JSONResponse(content=doc.result or {})
    finally:
        db.close()


@router.get("/export/csv/{id}")
def export_csv(id: int):
    db = SessionLocal()
    try:
        doc = db.query(Document).filter(Document.id == id).first()

        output = io.StringIO()
        writer = csv.writer(output)

        for key, value in (doc.result or {}).items():
            writer.writerow([key, value])

        output.seek(0)
        return StreamingResponse(output, media_type="text/csv")
    finally:
        db.close()