from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# Doctor
class DoctorBase(BaseModel):
    firstName: str
    lastName: str
    specialization: str
    mobile: str
    consultationFee: int
    department: str

class DoctorCreate(DoctorBase):
    doctorId: Optional[str] = None

class DoctorResponse(DoctorBase):
    doctorId: str

    class Config:
        from_attributes = True

# Department
class DepartmentBase(BaseModel):
    name: str
    floor: Optional[str] = None
    head: Optional[str] = None

class DepartmentCreate(DepartmentBase):
    deptId: Optional[str] = None

class DepartmentResponse(DepartmentBase):
    deptId: str

    class Config:
        from_attributes = True

# Appointment
class AppointmentBase(BaseModel):
    patientId: str
    doctorId: str
    date: str
    timeSlot: str
    type: str

class AppointmentCreate(AppointmentBase):
    appointmentId: Optional[str] = None

class AppointmentResponse(AppointmentBase):
    appointmentId: str
    status: str

    class Config:
        from_attributes = True

# Consultation
class ConsultationVitals(BaseModel):
    bp: Optional[str] = None
    pulse: Optional[str] = None
    temp: Optional[str] = None
    spo2: Optional[str] = None

class ConsultationBase(BaseModel):
    patientId: str
    doctorId: str
    appointmentId: Optional[str] = None
    symptoms: str
    diagnosis: str
    notes: Optional[str] = None
    bp: Optional[str] = None
    pulse: Optional[str] = None
    temp: Optional[str] = None
    spo2: Optional[str] = None
    followUpDate: Optional[str] = None

class ConsultationCreate(ConsultationBase):
    consultationId: Optional[str] = None

class ConsultationResponse(ConsultationBase):
    consultationId: str
    createdAt: datetime

    class Config:
        from_attributes = True

# Prescription
class PrescriptionBase(BaseModel):
    consultationId: str
    patientId: str
    doctorId: str

class PrescriptionCreate(PrescriptionBase):
    prescriptionId: Optional[str] = None

class PrescriptionResponse(PrescriptionBase):
    prescriptionId: str
    createdAt: datetime

    class Config:
        from_attributes = True

# PrescriptionItem
class PrescriptionItemBase(BaseModel):
    medicineName: str
    dosage: str
    frequency: str
    days: int
    instructions: Optional[str] = None

class PrescriptionItemCreate(PrescriptionItemBase):
    prescriptionId: str

class PrescriptionItemResponse(PrescriptionItemBase):
    itemId: str
    prescriptionId: str

    class Config:
        from_attributes = True

# LabTest
class LabTestBase(BaseModel):
    testName: str
    price: int

class LabTestCreate(LabTestBase):
    testId: Optional[str] = None

class LabTestResponse(LabTestBase):
    testId: str

    class Config:
        from_attributes = True

# RadiologyScan
class RadiologyScanBase(BaseModel):
    name: str
    price: int
    category: str

class RadiologyScanCreate(RadiologyScanBase):
    scanId: Optional[str] = None

class RadiologyScanResponse(RadiologyScanBase):
    scanId: str

    class Config:
        from_attributes = True

# LabOrder
class LabOrderBase(BaseModel):
    patientId: str
    doctorId: str
    orderDate: str

class LabOrderCreate(LabOrderBase):
    labOrderId: Optional[str] = None
    testIds: List[str]

class LabOrderResponse(LabOrderBase):
    labOrderId: str
    sampleCollected: bool
    sampleCollectedAt: Optional[str] = None
    reportGenerated: bool
    reportGeneratedAt: Optional[str] = None
    status: str

    class Config:
        from_attributes = True

# LabOrderItem
class LabOrderItemBase(BaseModel):
    labOrderId: str
    testId: str
    result: Optional[str] = None
    normalRange: Optional[str] = None
    status: str

class LabOrderItemCreate(LabOrderItemBase):
    pass

class LabOrderItemResponse(LabOrderItemBase):
    itemId: str

    class Config:
        from_attributes = True

# RadiologyOrder
class RadiologyOrderBase(BaseModel):
    patientId: str
    doctorId: str
    scanId: str
    orderDate: str

class RadiologyOrderCreate(RadiologyOrderBase):
    radiologyOrderId: Optional[str] = None

class RadiologyOrderResponse(RadiologyOrderBase):
    radiologyOrderId: str
    status: str
    reportText: Optional[str] = None
    imageUrl: Optional[str] = None

    class Config:
        from_attributes = True

# Surgery
class SurgeryBase(BaseModel):
    admissionId: str
    patientId: str
    surgeryName: str
    surgeonId: str
    assistantDoctor: Optional[str] = None
    otRoom: str
    scheduledDate: str
    scheduledTime: str

class SurgeryCreate(SurgeryBase):
    surgeryId: Optional[str] = None

class SurgeryResponse(SurgeryBase):
    surgeryId: str
    status: str
    otNotes: Optional[str] = None

    class Config:
        from_attributes = True

# OperationTheatre
class OperationTheatreBase(BaseModel):
    name: str

class OperationTheatreCreate(OperationTheatreBase):
    otId: Optional[str] = None

class OperationTheatreResponse(OperationTheatreBase):
    otId: str
    status: str

    class Config:
        from_attributes = True
