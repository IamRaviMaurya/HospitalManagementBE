from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# Employee
class EmployeeBase(BaseModel):
    name: str
    role: str
    department: str
    salary: int
    mobile: str

class EmployeeCreate(EmployeeBase):
    employeeId: Optional[str] = None

class EmployeeResponse(EmployeeBase):
    employeeId: str
    status: str

    class Config:
        from_attributes = True

# AttendanceLog
class AttendanceLogBase(BaseModel):
    employeeId: str
    date: str
    status: str
    clockIn: Optional[str] = None
    clockOut: Optional[str] = None

class AttendanceLogCreate(AttendanceLogBase):
    pass

class AttendanceLogResponse(AttendanceLogBase):
    logId: str

    class Config:
        from_attributes = True

# LeaveRequest
class LeaveRequestBase(BaseModel):
    employeeId: str
    leaveType: str
    startDate: str
    endDate: str

class LeaveRequestCreate(LeaveRequestBase):
    leaveId: Optional[str] = None

class LeaveRequestResponse(LeaveRequestBase):
    leaveId: str
    status: str

    class Config:
        from_attributes = True

# AuditLog
class AuditLogBase(BaseModel):
    username: str
    action: str
    details: Optional[str] = None
    timestamp: str

class AuditLogCreate(AuditLogBase):
    logId: Optional[str] = None

class AuditLogResponse(AuditLogBase):
    logId: str

    class Config:
        from_attributes = True

# NursingNote
class NursingNoteBase(BaseModel):
    admissionId: str
    noteText: str
    recordedBy: str
    createdAt: str

class NursingNoteCreate(NursingNoteBase):
    pass

class NursingNoteResponse(NursingNoteBase):
    noteId: str

    class Config:
        from_attributes = True

# PatientVital
class PatientVitalBase(BaseModel):
    admissionId: str
    temp: float
    pulse: int
    bp: str
    spo2: int
    recordedAt: str
    recordedBy: str

class PatientVitalCreate(PatientVitalBase):
    pass

class PatientVitalResponse(PatientVitalBase):
    vitalId: str

    class Config:
        from_attributes = True

# MedicineAdministration
class MedicineAdministrationBase(BaseModel):
    admissionId: str
    medicineName: str
    dosage: str
    time: str
    status: Optional[str] = "Pending"
    givenBy: Optional[str] = None

class MedicineAdministrationCreate(MedicineAdministrationBase):
    pass

class MedicineAdministrationResponse(MedicineAdministrationBase):
    adminId: str

    class Config:
        from_attributes = True

# DoctorRound
class DoctorRoundBase(BaseModel):
    admissionId: str
    doctorId: str
    roundNotes: str
    progressStatus: Optional[str] = "Stable"
    createdAt: str

class DoctorRoundCreate(DoctorRoundBase):
    pass

class DoctorRoundResponse(DoctorRoundBase):
    roundId: str

    class Config:
        from_attributes = True
