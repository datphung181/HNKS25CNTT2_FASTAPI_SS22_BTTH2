from pydantic import BaseModel


class PrescriptionCreate(BaseModel):
    patient_name: str
    medicine: str
    quantity: int


class PrescriptionResponse(BaseModel):
    id: int
    patient_name: str
    medicine: str
    quantity: int
    doctor_id: int
