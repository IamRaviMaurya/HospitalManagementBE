from sqlalchemy import Column, String, DateTime, Text
from app.database import Base
import datetime

class Patient(Base):
    __tablename__ = "patients"

    patientId = Column(String, primary_key=True, index=True)
    firstName = Column(String, nullable=False)
    lastName = Column(String, nullable=False)
    gender = Column(String, nullable=False)
    dob = Column(String, nullable=False)
    mobile = Column(String, nullable=False, index=True)
    email = Column(String, nullable=True)
    address = Column(String, nullable=True)
    city = Column(String, nullable=True)
    state = Column(String, nullable=True)
    medicalHistory = Column(Text, nullable=True)
    allergies = Column(Text, nullable=True)
    emergencyContact = Column(String, nullable=True)
    createdAt = Column(DateTime, default=datetime.datetime.utcnow)

class Admission(Base):
    __tablename__ = "admissions"

    admissionId = Column(String, primary_key=True, index=True)
    patientId = Column(String, nullable=False, index=True)
    doctorId = Column(String, nullable=False)
    admissionDate = Column(String, nullable=False)
    dischargeDate = Column(String, nullable=True)
    admissionType = Column(String, nullable=False)  # Planned, Emergency, etc.
    attendantName = Column(String, nullable=True)
    attendantMobile = Column(String, nullable=True)
    bedId = Column(String, nullable=True)
    status = Column(String, default="Admitted")  # Admitted, Discharged
