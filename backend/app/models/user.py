from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    cabinet_id = Column(Integer, ForeignKey("cabinets.id"), nullable=False)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    role = Column(String)  # admin / courtier / assistant
