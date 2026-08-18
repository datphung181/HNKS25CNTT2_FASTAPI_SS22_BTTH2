from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class PrescriptionModel(Base):
    __tablename__ = "prescriptions"
    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_name = Column(String(100), nullable=False)
    medicine = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False)
    doctor_id = Column(Integer, ForeignKey("medical_staffs.id"), nullable=False)
    doctor = relationship("MedicalStaffModel")
