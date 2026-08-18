from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas.medical_schema import MedicalRegister, MedicalLogin, TokenResponse
from services.medical_service import register_medical, login_medical

router = APIRouter(prefix="/api/v1/medical", tags=["Medical Authentication"])


@router.post("/register")
def register(data: MedicalRegister, db: Session = Depends(get_db)):
    staff = register_medical(db, data)

    return {
        "message": "Đăng ký thành công",
        "username": staff.username,
        "role": staff.role,
    }


@router.post("/login", response_model=TokenResponse)
def login(data: MedicalLogin, db: Session = Depends(get_db)):
    token = login_medical(db, data)

    return {"access_token": token, "token_type": "bearer"}
