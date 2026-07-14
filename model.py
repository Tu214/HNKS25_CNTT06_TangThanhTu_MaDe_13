from sqlalchemy import Column, Integer, String
from database import Base

class PatientModel(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(255))
    phone_number = Column(String(255))
    address = Column(String(255))
    isurance_type  = Column(String(255))

