from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import models, schemas, services

router = APIRouter(prefix="/api/v1")

@router.post("/medical/register", status_code=status.HTTP_201_CREATED)
def register_staff(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Tên đăng nhập đã được sử dụng")
    
    hashed_pw = services.get_password_hash(user.password)
    new_user = models.User(username=user.username, hashed_password=hashed_pw, role=user.role)
    
    db.add(new_user)
    db.commit()
    return {"message": "Đăng ký thành công", "username": user.username, "role": user.role}

@router.post("/medical/login", response_model=schemas.Token)
def login_staff(user_credentials: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == user_credentials.username).first()
    
    invalid_cred_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Thông tin đăng nhập không chính xác", 
    )
    
    if not user or not services.verify_password(user_credentials.password, user.hashed_password):
        raise invalid_cred_exception
        
    access_token = services.create_access_token(
        data={"sub": user.username, "role": user.role}
    )
    
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/prescriptions")
def create_prescription(
    prescription: schemas.PrescriptionCreate,
    current_user: dict = Depends(services.require_roles(["doctor"])) 
):
    return {
        "message": "Đơn thuốc đã được ký điện tử thành công",
        "doctor_in_charge": current_user["username"],
        "data": prescription
    }

@router.get("/prescriptions/view")
def view_prescriptions(
    current_user: dict = Depends(services.require_roles(["doctor", "pharmacist"]))
):
    return {
        "message": "Truy xuất hệ thống thành công",
        "accessed_by": current_user["username"],
        "role": current_user["role"],
        "prescriptions": [
            {"id": 1, "patient": "Nguyen Van A", "medications": "Paracetamol 500mg"}
        ]
    }