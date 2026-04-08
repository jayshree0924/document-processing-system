from sqlalchemy import Column, Integer, String, JSON, DateTime
from datetime import datetime
from .database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    file_size = Column(Integer)

    status = Column(String, default="Queued")
    progress = Column(Integer, default=0)

    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)

    processing_time = Column(String, nullable=True)

    result = Column(JSON, nullable=True)
    
    
    
    is_finalized = Column(String, default="No")
    
    