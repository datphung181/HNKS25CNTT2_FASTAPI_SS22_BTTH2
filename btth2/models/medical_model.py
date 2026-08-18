from sqlalchemy import Column, Integer, String
from database import Base


class MedicalStaffModel(Base):
    __tablename__ = "medical_staffs"
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False)
