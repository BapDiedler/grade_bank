from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base

class Client(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True)
    cabinet_id = Column(Integer, ForeignKey("cabinets.id"))
    full_name = Column(String)
    type = Column(String)  # physique / morale
