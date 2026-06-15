from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.clinical import Appointment
from app.schemas.clinical import AppointmentCreate, AppointmentResponse
from typing import List
import datetime

router = APIRouter(prefix="/api", tags=["OPD Appointments"])

@router.post("/appointments", response_model=AppointmentResponse)
def create_appointment(appointment: AppointmentCreate, db: Session = Depends(get_db)):
    appointment_id = appointment.appointmentId or f"APT{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    # Check if slot already booked for doctor on that date
    conflict = db.query(Appointment).filter(
        Appointment.doctorId == appointment.doctorId,
        Appointment.date == appointment.date,
        Appointment.timeSlot == appointment.timeSlot,
        Appointment.status == "Scheduled"
    ).first()
    
    if conflict:
        raise HTTPException(status_code=400, detail="This time slot is already booked for this specialist.")

    db_apt = Appointment(
        appointmentId=appointment_id,
        patientId=appointment.patientId,
        doctorId=appointment.doctorId,
        date=appointment.date,
        timeSlot=appointment.timeSlot,
        type=appointment.type,
        status="Scheduled"
    )
    db.add(db_apt)
    db.commit()
    db.refresh(db_apt)
    return db_apt

@router.get("/appointments", response_model=List[AppointmentResponse])
def get_appointments(db: Session = Depends(get_db)):
    return db.query(Appointment).all()

@router.put("/appointments/{appointment_id}/status", response_model=AppointmentResponse)
def update_appointment_status(appointment_id: str, status: str, db: Session = Depends(get_db)):
    apt = db.query(Appointment).filter(Appointment.appointmentId == appointment_id).first()
    if not apt:
        raise HTTPException(status_code=404, detail="Appointment schedule not found.")
        
    apt.status = status
    db.commit()
    db.refresh(apt)
    return apt
