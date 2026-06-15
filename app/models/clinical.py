from sqlalchemy import Column, String, Integer, Float, Boolean, Text, DateTime
from app.database import Base
import datetime

class Doctor(Base):
    __tablename__ = "doctors"

    doctorId = Column(String, primary_key=True, index=True)
    firstName = Column(String, nullable=False)
    lastName = Column(String, nullable=False)
    specialization = Column(String, nullable=False)
    mobile = Column(String, nullable=False)
    consultationFee = Column(Integer, default=300)
    department = Column(String, nullable=False)

class Department(Base):
    __tablename__ = "departments"

    deptId = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    floor = Column(String, nullable=True)
    head = Column(String, nullable=True)

class Appointment(Base):
    __tablename__ = "appointments"

    appointmentId = Column(String, primary_key=True, index=True)
    patientId = Column(String, nullable=False, index=True)
    doctorId = Column(String, nullable=False, index=True)
    date = Column(String, nullable=False)
    timeSlot = Column(String, nullable=False)
    type = Column(String, default="Walk-in")  # Walk-in, Online
    status = Column(String, default="Scheduled")  # Scheduled, Completed, Cancelled

class Consultation(Base):
    __tablename__ = "consultations"

    consultationId = Column(String, primary_key=True, index=True)
    patientId = Column(String, nullable=False, index=True)
    doctorId = Column(String, nullable=False)
    appointmentId = Column(String, nullable=True)
    symptoms = Column(Text, nullable=False)
    diagnosis = Column(String, nullable=False)
    notes = Column(Text, nullable=True)
    bp = Column(String, nullable=True)
    pulse = Column(String, nullable=True)
    temp = Column(String, nullable=True)
    spo2 = Column(String, nullable=True)
    followUpDate = Column(String, nullable=True)
    createdAt = Column(DateTime, default=datetime.datetime.utcnow)

class Prescription(Base):
    __tablename__ = "prescriptions"

    prescriptionId = Column(String, primary_key=True, index=True)
    consultationId = Column(String, nullable=False, index=True)
    patientId = Column(String, nullable=False)
    doctorId = Column(String, nullable=False)
    createdAt = Column(DateTime, default=datetime.datetime.utcnow)

class PrescriptionItem(Base):
    __tablename__ = "prescription_items"

    itemId = Column(String, primary_key=True, index=True)
    prescriptionId = Column(String, nullable=False, index=True)
    medicineName = Column(String, nullable=False)
    dosage = Column(String, nullable=False)  # e.g. 500mg
    frequency = Column(String, nullable=False)  # e.g. Twice daily
    days = Column(Integer, default=5)
    instructions = Column(String, nullable=True)  # e.g. After meals

class LabTest(Base):
    __tablename__ = "lab_tests"

    testId = Column(String, primary_key=True, index=True)
    testName = Column(String, nullable=False)
    price = Column(Integer, nullable=False)

class RadiologyScan(Base):
    __tablename__ = "radiology_scans"

    scanId = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    category = Column(String, nullable=False)  # X-Ray, CT Scan, MRI, Ultrasound

class LabOrder(Base):
    __tablename__ = "lab_orders"

    labOrderId = Column(String, primary_key=True, index=True)
    patientId = Column(String, nullable=False, index=True)
    doctorId = Column(String, nullable=False)
    orderDate = Column(String, nullable=False)
    sampleCollected = Column(Boolean, default=False)
    sampleCollectedAt = Column(String, nullable=True)
    reportGenerated = Column(Boolean, default=False)
    reportGeneratedAt = Column(String, nullable=True)
    status = Column(String, default="Ordered")  # Ordered, Sample Collected, Completed

class LabOrderItem(Base):
    __tablename__ = "lab_order_items"

    itemId = Column(String, primary_key=True, index=True)
    labOrderId = Column(String, nullable=False, index=True)
    testId = Column(String, nullable=False)
    result = Column(String, nullable=True)
    normalRange = Column(String, nullable=True)
    status = Column(String, default="Pending")

class RadiologyOrder(Base):
    __tablename__ = "radiology_orders"

    radiologyOrderId = Column(String, primary_key=True, index=True)
    patientId = Column(String, nullable=False, index=True)
    doctorId = Column(String, nullable=False)
    scanId = Column(String, nullable=False)
    orderDate = Column(String, nullable=False)
    status = Column(String, default="Ordered")  # Ordered, Completed
    reportText = Column(Text, nullable=True)
    imageUrl = Column(String, nullable=True)

class Surgery(Base):
    __tablename__ = "surgeries"

    surgeryId = Column(String, primary_key=True, index=True)
    admissionId = Column(String, nullable=False, index=True)
    patientId = Column(String, nullable=False)
    surgeryName = Column(String, nullable=False)
    surgeonId = Column(String, nullable=False)
    assistantDoctor = Column(String, nullable=True)
    otRoom = Column(String, nullable=False)
    scheduledDate = Column(String, nullable=False)
    scheduledTime = Column(String, nullable=False)
    status = Column(String, default="Scheduled")  # Scheduled, Completed, Cancelled
    otNotes = Column(Text, nullable=True)

class OperationTheatre(Base):
    __tablename__ = "operation_theatres"

    otId = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    status = Column(String, default="Available")  # Available, Occupied, Maintenance
