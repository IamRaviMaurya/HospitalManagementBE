from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# Room
class RoomBase(BaseModel):
    roomNumber: str
    roomType: str
    chargesPerDay: int
    floor: str
    wardName: str

class RoomCreate(RoomBase):
    roomId: Optional[str] = None

class RoomResponse(RoomBase):
    roomId: str
    status: str

    class Config:
        from_attributes = True

# Bed
class BedBase(BaseModel):
    roomId: str
    bedNumber: str

class BedCreate(BedBase):
    bedId: Optional[str] = None

class BedResponse(BedBase):
    bedId: str
    status: str

    class Config:
        from_attributes = True

# BedAllocation
class BedAllocationBase(BaseModel):
    admissionId: str
    bedId: str
    startDate: str

class BedAllocationCreate(BedAllocationBase):
    allocationId: Optional[str] = None

class BedAllocationResponse(BedAllocationBase):
    allocationId: str
    endDate: Optional[str] = None

    class Config:
        from_attributes = True

# Bill
class BillBase(BaseModel):
    patientId: str
    admissionId: Optional[str] = None
    totalAmount: Optional[int] = 0
    paidAmount: Optional[int] = 0
    status: Optional[str] = "Pending"

class BillCreate(BillBase):
    billId: Optional[str] = None

class BillResponse(BillBase):
    billId: str
    createdAt: datetime

    class Config:
        from_attributes = True

# BillItem
class BillItemBase(BaseModel):
    serviceType: str
    referenceId: Optional[str] = None
    amount: int

class BillItemCreate(BillItemBase):
    billId: str

class BillItemResponse(BillItemBase):
    itemId: str
    billId: str

    class Config:
        from_attributes = True

# Payment
class PaymentBase(BaseModel):
    billId: str
    amount: int
    paymentMode: str
    paymentDate: str

class PaymentCreate(PaymentBase):
    paymentId: Optional[str] = None

class PaymentResponse(PaymentBase):
    paymentId: str

    class Config:
        from_attributes = True

# InsuranceCompany
class InsuranceCompanyBase(BaseModel):
    name: str
    phone: Optional[str] = None
    email: Optional[str] = None

class InsuranceCompanyCreate(InsuranceCompanyBase):
    companyId: Optional[str] = None

class InsuranceCompanyResponse(InsuranceCompanyBase):
    companyId: str
    cashlessAllowed: int

    class Config:
        from_attributes = True

# InsuranceClaim
class InsuranceClaimBase(BaseModel):
    billId: str
    patientId: str
    companyName: str
    preAuthAmount: float
    claimedAmount: float
    approvedAmount: Optional[float] = 0.0
    status: Optional[str] = "Submitted"
    trackingNumber: Optional[str] = None

class InsuranceClaimCreate(InsuranceClaimBase):
    claimId: Optional[str] = None

class InsuranceClaimResponse(InsuranceClaimBase):
    claimId: str
    approvedDate: Optional[str] = None

    class Config:
        from_attributes = True

# Discharge
class DischargeBase(BaseModel):
    admissionId: str
    summary: str
    advice: str
    followUpDate: Optional[str] = None

class DischargeCreate(DischargeBase):
    dischargeId: Optional[str] = None

class DischargeResponse(DischargeBase):
    dischargeId: str
    createdAt: datetime

    class Config:
        from_attributes = True
