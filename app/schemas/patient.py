from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PatientBase(BaseModel):
    firstName: str
    lastName: str
    gender: str
    dob: str
    mobile: str
    email: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    medicalHistory: Optional[str] = None
    allergies: Optional[str] = None
    emergencyContact: Optional[str] = None

class PatientCreate(PatientBase):
    patientId: Optional[str] = None

class PatientResponse(PatientBase):
    patientId: str
    createdAt: datetime

    class Config:
        from_attributes = True

class AdmissionBase(BaseModel):
    patientId: str
    doctorId: str
    admissionDate: str
    admissionType: str
    attendantName: Optional[str] = None
    attendantMobile: Optional[str] = None
    bedId: Optional[str] = None

class AdmissionCreate(AdmissionBase):
    admissionId: Optional[str] = None

class AdmissionResponse(AdmissionBase):
    admissionId: str
    dischargeDate: Optional[str] = None
    status: str

    class Config:
        from_attributes = True
