from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from app.core.database import Base
from datetime import datetime

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True)
    dossier_id = Column(Integer, ForeignKey("dossiers.id"))
    type = Column(String)
    path = Column(String)
    status = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
