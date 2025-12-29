from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime
from app.core.database import Base
from datetime import datetime

class Dossier(Base):
    __tablename__ = "dossiers"

    id = Column(Integer, primary_key=True)
    cabinet_id = Column(Integer, ForeignKey("cabinets.id"))
    client_id = Column(Integer, ForeignKey("clients.id"))
    type = Column(String)
    status = Column(String)
    score_completude = Column(Float, default=0)
    score_risque = Column(Float, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
