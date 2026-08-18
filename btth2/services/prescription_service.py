from sqlalchemy.orm import Session

from models.medical_model import MedicalStaffModel
from models.prescription_model import PrescriptionModel
from schemas.prescription_schema import PrescriptionCreate


def create_prescription(db: Session, data: PrescriptionCreate, username: str):
    doctor = (
        db.query(MedicalStaffModel)
        .filter(MedicalStaffModel.username == username)
        .first()
    )

    new_prescription = PrescriptionModel(
        patient_name=data.patient_name,
        medicine=data.medicine,
        quantity=data.quantity,
        doctor_id=doctor.id,
    )

    db.add(new_prescription)
    db.commit()
    db.refresh(new_prescription)

    return new_prescription


def get_all_prescriptions(db: Session):
    return db.query(PrescriptionModel).all()
