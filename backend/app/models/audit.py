from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from app.core.database import Base
from datetime import datetime

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True)
    dossier_id = Column(Integer)
    user_id = Column(Integer)
    action = Column(String)
    old_value = Column(String)
    new_value = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
