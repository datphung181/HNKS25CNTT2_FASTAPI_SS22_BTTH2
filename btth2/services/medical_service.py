from fastapi import HTTPException
from sqlalchemy.orm import Session

from models.medical_model import MedicalStaffModel
from schemas.medical_schema import MedicalRegister, MedicalLogin
from security.security import hash_password, verify_password, create_access_token


def register_medical(db: Session, data: MedicalRegister):
    old_staff = (
        db.query(MedicalStaffModel)
        .filter(MedicalStaffModel.username == data.username)
        .first()
    )

    if old_staff is not None:
        raise HTTPException(status_code=400, detail="Username đã tồn tại")

    hashed_password = hash_password(data.password)

    new_staff = MedicalStaffModel(
        username=data.username, password=hashed_password, role=data.role
    )

    db.add(new_staff)
    db.commit()
    db.refresh(new_staff)

    return new_staff


def login_medical(db: Session, data: MedicalLogin):
    staff = (
        db.query(MedicalStaffModel)
        .filter(MedicalStaffModel.username == data.username)
        .first()
    )
    if staff is None:
        raise HTTPException(
            status_code=401, detail="Thông tin đăng nhập không chính xác"
        )

    password_correct = verify_password(data.password, staff.password)

    if password_correct is False:
        raise HTTPException(
            status_code=401, detail="Thông tin đăng nhập không chính xác"
        )

    token = create_access_token(staff.username, staff.role)

    return token
