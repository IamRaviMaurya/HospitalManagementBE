from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.patient import Patient, Admission
from app.models.billing import Bed, Bill, BillItem
from app.schemas.patient import PatientCreate, PatientResponse, AdmissionCreate, AdmissionResponse
from typing import List
import datetime

router = APIRouter(prefix="/api", tags=["Patients & Admissions"])

@router.post("/patients", response_model=PatientResponse)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):
    patient_id = patient.patientId or f"P{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    # Check if patient mobile already registered
    existing = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Patient with this ID already exists.")
        
    db_patient = Patient(
        patientId=patient_id,
        firstName=patient.firstName,
        lastName=patient.lastName,
        gender=patient.gender,
        dob=patient.dob,
        mobile=patient.mobile,
        email=patient.email,
        address=patient.address,
        city=patient.city,
        state=patient.state,
        medicalHistory=patient.medicalHistory,
        allergies=patient.allergies,
        emergencyContact=patient.emergencyContact
    )
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

@router.get("/patients", response_model=List[PatientResponse])
def get_patients(db: Session = Depends(get_db)):
    return db.query(Patient).all()

@router.post("/admissions", response_model=AdmissionResponse)
def create_admission(admission: AdmissionCreate, db: Session = Depends(get_db)):
    admission_id = admission.admissionId or f"ADM{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    # Verify patient exists
    pat = db.query(Patient).filter(Patient.patientId == admission.patientId).first()
    if not pat:
        raise HTTPException(status_code=404, detail="Patient record not found. Please register patient first.")
        
    # Check if patient already admitted
    active_adm = db.query(Admission).filter(Admission.patientId == admission.patientId, Admission.status == "Admitted").first()
    if active_adm:
        raise HTTPException(status_code=400, detail="Patient is already admitted in a ward.")

    db_admission = Admission(
        admissionId=admission_id,
        patientId=admission.patientId,
        doctorId=admission.doctorId,
        admissionDate=admission.admissionDate,
        admissionType=admission.admissionType,
        attendantName=admission.attendantName,
        attendantMobile=admission.attendantMobile,
        bedId=admission.bedId,
        status="Admitted"
    )
    db.add(db_admission)

    # If bed selected, mark bed status as Occupied
    if admission.bedId:
        bed = db.query(Bed).filter(Bed.bedId == admission.bedId).first()
        if bed:
            bed.status = "Occupied"

    db.commit()
    db.refresh(db_admission)
    return db_admission

@router.get("/admissions", response_model=List[AdmissionResponse])
def get_admissions(db: Session = Depends(get_db)):
    return db.query(Admission).all()
