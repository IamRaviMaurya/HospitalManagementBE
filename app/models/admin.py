from sqlalchemy import Column, String, Integer, DateTime, Text, Float
from app.database import Base
import datetime

class Employee(Base):
    __tablename__ = "employees"

    employeeId = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    role = Column(String, nullable=False)  # Doctor, Nurse, Front Desk, Driver, Lab Tech
    department = Column(String, nullable=False)
    salary = Column(Integer, default=0)
    mobile = Column(String, nullable=False)
    status = Column(String, default="Active")  # Active, Terminated

class AttendanceLog(Base):
    __tablename__ = "attendance_logs"

    logId = Column(String, primary_key=True, index=True)
    employeeId = Column(String, nullable=False, index=True)
    date = Column(String, nullable=False)
    status = Column(String, nullable=False)  # Present, Absent, Half Day
    clockIn = Column(String, nullable=True)
    clockOut = Column(String, nullable=True)

class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    leaveId = Column(String, primary_key=True, index=True)
    employeeId = Column(String, nullable=False, index=True)
    leaveType = Column(String, nullable=False)  # Sick Leave, Casual Leave, etc.
    startDate = Column(String, nullable=False)
    endDate = Column(String, nullable=False)
    status = Column(String, default="Pending")  # Pending, Approved, Rejected

class AuditLog(Base):
    __tablename__ = "audit_logs"

    logId = Column(String, primary_key=True, index=True)
    username = Column(String, nullable=False, index=True)
    action = Column(String, nullable=False)
    details = Column(Text, nullable=True)
    timestamp = Column(String, nullable=False)

class NursingNote(Base):
    __tablename__ = "nursing_notes"

    noteId = Column(String, primary_key=True, index=True)
    admissionId = Column(String, nullable=False, index=True)
    noteText = Column(Text, nullable=False)
    recordedBy = Column(String, nullable=False)
    createdAt = Column(String, nullable=False)

class PatientVital(Base):
    __tablename__ = "patient_vitals"

    vitalId = Column(String, primary_key=True, index=True)
    admissionId = Column(String, nullable=False, index=True)
    temp = Column(Float, nullable=False)
    pulse = Column(Integer, nullable=False)
    bp = Column(String, nullable=False)
    spo2 = Column(Integer, nullable=False)
    recordedAt = Column(String, nullable=False)
    recordedBy = Column(String, nullable=False)

class MedicineAdministration(Base):
    __tablename__ = "medicine_administrations"

    adminId = Column(String, primary_key=True, index=True)
    admissionId = Column(String, nullable=False, index=True)
    medicineName = Column(String, nullable=False)
    dosage = Column(String, nullable=False)
    time = Column(String, nullable=False)
    status = Column(String, default="Pending")  # Given, Pending
    givenBy = Column(String, nullable=True)

class DoctorRound(Base):
    __tablename__ = "doctor_rounds"

    roundId = Column(String, primary_key=True, index=True)
    admissionId = Column(String, nullable=False, index=True)
    doctorId = Column(String, nullable=False, index=True)
    roundNotes = Column(Text, nullable=False)
    progressStatus = Column(String, default="Stable")  # Stable, Improving, Critical
    createdAt = Column(String, nullable=False)
