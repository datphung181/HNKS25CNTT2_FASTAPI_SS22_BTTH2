from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.prescription_schema import PrescriptionCreate, PrescriptionResponse
from security.security import get_current_user
from services.prescription_service import create_prescription, get_all_prescriptions

router = APIRouter(prefix="/api/v1/prescriptions", tags=["Prescriptions"])


@router.post("", response_model=PrescriptionResponse)
def create_new_prescription(
    data: PrescriptionCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):

    if current_user["role"] != "doctor":
        raise HTTPException(status_code=403, detail="Không đủ quyền hạn")

    prescription = create_prescription(db, data, current_user["username"])

    return prescription


@router.get("/view", response_model=list[PrescriptionResponse])
def view_prescriptions(
    current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)
):
    return get_all_prescriptions(db)
