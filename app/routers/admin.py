from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.clinical import Doctor, Department
from app.models.admin import Employee, AttendanceLog, LeaveRequest, AuditLog, NursingNote, PatientVital, MedicineAdministration
from app.schemas.clinical import DoctorCreate, DoctorResponse, DepartmentCreate, DepartmentResponse
from app.schemas.admin import (
    EmployeeCreate, EmployeeResponse,
    AttendanceLogCreate, AttendanceLogResponse,
    LeaveRequestCreate, LeaveRequestResponse,
    AuditLogCreate, AuditLogResponse,
    NursingNoteCreate, NursingNoteResponse,
    PatientVitalCreate, PatientVitalResponse,
    MedicineAdministrationCreate, MedicineAdministrationResponse
)
from typing import List
import datetime

router = APIRouter(prefix="/api", tags=["Hospital Administration"])

# Departments
@router.post("/departments", response_model=DepartmentResponse)
def create_department(dept: DepartmentCreate, db: Session = Depends(get_db)):
    d_id = dept.deptId or f"DEP{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    # Check if duplicate name
    dup = db.query(Department).filter(Department.name == dept.name).first()
    if dup:
        raise HTTPException(status_code=400, detail="Department with this name already exists.")

    db_dept = Department(
        deptId=d_id,
        name=dept.name,
        floor=dept.floor,
        head=dept.head
    )
    db.add(db_dept)
    db.commit()
    db.refresh(db_dept)
    return db_dept

@router.get("/departments", response_model=List[DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    return db.query(Department).all()

# Doctors
@router.post("/doctors", response_model=DoctorResponse)
def create_doctor(doctor: DoctorCreate, db: Session = Depends(get_db)):
    doc_id = doctor.doctorId or f"D{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_doc = Doctor(
        doctorId=doc_id,
        firstName=doctor.firstName,
        lastName=doctor.lastName,
        specialization=doctor.specialization,
        mobile=doctor.mobile,
        consultationFee=doctor.consultationFee,
        department=doctor.department
    )
    db.add(db_doc)
    db.commit()
    db.refresh(db_doc)
    return db_doc

@router.get("/doctors", response_model=List[DoctorResponse])
def get_doctors(db: Session = Depends(get_db)):
    return db.query(Doctor).all()

# HR Employees
@router.post("/employees", response_model=EmployeeResponse)
def register_employee(emp: EmployeeCreate, db: Session = Depends(get_db)):
    emp_id = emp.employeeId or f"EMP{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_emp = Employee(
        employeeId=emp_id,
        name=emp.name,
        role=emp.role,
        department=emp.department,
        salary=emp.salary,
        mobile=emp.mobile,
        status="Active"
    )
    db.add(db_emp)
    db.commit()
    db.refresh(db_emp)
    return db_emp

@router.get("/employees", response_model=List[EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):
    return db.query(Employee).all()

# Roster Attendance
@router.post("/attendance", response_model=AttendanceLogResponse)
def log_attendance(log: AttendanceLogCreate, db: Session = Depends(get_db)):
    log_id = f"AT{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    # Check if duplicate entry for date
    existing = db.query(AttendanceLog).filter(
        AttendanceLog.employeeId == log.employeeId,
        AttendanceLog.date == log.date
    ).first()
    if existing:
        existing.status = log.status
        existing.clockIn = log.clockIn
        existing.clockOut = log.clockOut
        db.commit()
        db.refresh(existing)
        return existing

    db_log = AttendanceLog(
        logId=log_id,
        employeeId=log.employeeId,
        date=log.date,
        status=log.status,
        clockIn=log.clockIn,
        clockOut=log.clockOut
    )
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log

@router.get("/attendance", response_model=List[AttendanceLogResponse])
def get_attendance(db: Session = Depends(get_db)):
    return db.query(AttendanceLog).all()

# Leave Requests
@router.post("/leaves", response_model=LeaveRequestResponse)
def apply_leave(leave: LeaveRequestCreate, db: Session = Depends(get_db)):
    l_id = leave.leaveId or f"LV{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_leave = LeaveRequest(
        leaveId=l_id,
        employeeId=leave.employeeId,
        leaveType=leave.leaveType,
        startDate=leave.startDate,
        endDate=leave.endDate,
        status="Pending"
    )
    db.add(db_leave)
    db.commit()
    db.refresh(db_leave)
    return db_leave

@router.get("/leaves", response_model=List[LeaveRequestResponse])
def get_leaves(db: Session = Depends(get_db)):
    return db.query(LeaveRequest).all()

@router.put("/leaves/{leave_id}/status", response_model=LeaveRequestResponse)
def update_leave_status(leave_id: str, status: str, db: Session = Depends(get_db)):
    lv = db.query(LeaveRequest).filter(LeaveRequest.leaveId == leave_id).first()
    if not lv:
        raise HTTPException(status_code=404, detail="Leave request not found.")
    lv.status = status
    db.commit()
    db.refresh(lv)
    return lv

# System Security Audits
@router.post("/audit-logs", response_model=AuditLogResponse)
def post_audit_log(log: AuditLogCreate, db: Session = Depends(get_db)):
    log_id = log.logId or f"AUD{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_log = AuditLog(
        logId=log_id,
        username=log.username,
        action=log.action,
        details=log.details,
        timestamp=log.timestamp
    )
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log

@router.get("/audit-logs", response_model=List[AuditLogResponse])
def get_audit_logs(db: Session = Depends(get_db)):
    return db.query(AuditLog).all()

# Nursing Notes
@router.post("/nursing-notes", response_model=NursingNoteResponse)
def create_nursing_note(note: NursingNoteCreate, db: Session = Depends(get_db)):
    n_id = f"NN{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_note = NursingNote(
        noteId=n_id,
        admissionId=note.admissionId,
        noteText=note.noteText,
        recordedBy=note.recordedBy,
        createdAt=note.createdAt
    )
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note

@router.get("/nursing-notes", response_model=List[NursingNoteResponse])
def get_nursing_notes(db: Session = Depends(get_db)):
    return db.query(NursingNote).all()

# Patient Vitals
@router.post("/patient-vitals", response_model=PatientVitalResponse)
def create_patient_vital(vital: PatientVitalCreate, db: Session = Depends(get_db)):
    v_id = f"V{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_vital = PatientVital(
        vitalId=v_id,
        admissionId=vital.admissionId,
        temp=vital.temp,
        pulse=vital.pulse,
        bp=vital.bp,
        spo2=vital.spo2,
        recordedAt=vital.recordedAt,
        recordedBy=vital.recordedBy
    )
    db.add(db_vital)
    db.commit()
    db.refresh(db_vital)
    return db_vital

@router.get("/patient-vitals", response_model=List[PatientVitalResponse])
def get_patient_vitals(db: Session = Depends(get_db)):
    return db.query(PatientVital).all()

# Medicine Administrations
@router.post("/medicine-administrations", response_model=MedicineAdministrationResponse)
def create_medicine_administration(admin: MedicineAdministrationCreate, db: Session = Depends(get_db)):
    a_id = f"MA{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_admin = MedicineAdministration(
        adminId=a_id,
        admissionId=admin.admissionId,
        medicineName=admin.medicineName,
        dosage=admin.dosage,
        time=admin.time,
        status=admin.status or "Pending",
        givenBy=admin.givenBy
    )
    db.add(db_admin)
    db.commit()
    db.refresh(db_admin)
    return db_admin

@router.get("/medicine-administrations", response_model=List[MedicineAdministrationResponse])
def get_medicine_administrations(db: Session = Depends(get_db)):
    return db.query(MedicineAdministration).all()

@router.put("/medicine-administrations/{admin_id}/status", response_model=MedicineAdministrationResponse)
def update_medicine_administration_status(admin_id: str, status: str, givenBy: str, db: Session = Depends(get_db)):
    ma = db.query(MedicineAdministration).filter(MedicineAdministration.adminId == admin_id).first()
    if not ma:
        raise HTTPException(status_code=404, detail="Medication record not found.")
    ma.status = status
    ma.givenBy = givenBy
    db.commit()
    db.refresh(ma)
    return ma
