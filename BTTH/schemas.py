from pydantic import BaseModel, Field
from typing import Literal

class UserCreate(BaseModel):
    username: str
    password: str
    role: Literal["doctor", "pharmacist"]

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class PrescriptionCreate(BaseModel):
    patient_name: str
    medications: str
    notes: str = ""