from sqlalchemy import Column, String, Integer, Float, DateTime, Text
from app.database import Base
import datetime

class Room(Base):
    __tablename__ = "rooms"

    roomId = Column(String, primary_key=True, index=True)
    roomNumber = Column(String, nullable=False, unique=True)
    roomType = Column(String, nullable=False)  # General, Private, ICU
    chargesPerDay = Column(Integer, nullable=False)
    floor = Column(String, nullable=False)
    wardName = Column(String, nullable=False)
    status = Column(String, default="Available")

class Bed(Base):
    __tablename__ = "beds"

    bedId = Column(String, primary_key=True, index=True)
    roomId = Column(String, nullable=False, index=True)
    bedNumber = Column(String, nullable=False)
    status = Column(String, default="Available")  # Available, Occupied, Cleaning, Reserved

class BedAllocation(Base):
    __tablename__ = "bed_allocations"

    allocationId = Column(String, primary_key=True, index=True)
    admissionId = Column(String, nullable=False, index=True)
    bedId = Column(String, nullable=False, index=True)
    startDate = Column(String, nullable=False)
    endDate = Column(String, nullable=True)

class Bill(Base):
    __tablename__ = "bills"

    billId = Column(String, primary_key=True, index=True)
    patientId = Column(String, nullable=False, index=True)
    admissionId = Column(String, nullable=True, index=True)
    totalAmount = Column(Integer, default=0)
    paidAmount = Column(Integer, default=0)
    status = Column(String, default="Pending")  # Pending, Paid
    createdAt = Column(DateTime, default=datetime.datetime.utcnow)

class BillItem(Base):
    __tablename__ = "bill_items"

    itemId = Column(String, primary_key=True, index=True)
    billId = Column(String, nullable=False, index=True)
    serviceType = Column(String, nullable=False)  # Room Rent, Doctor Fees, Lab Test, etc.
    referenceId = Column(String, nullable=True)  # Links to specific services or RXs
    amount = Column(Integer, nullable=False)

class Payment(Base):
    __tablename__ = "payments"

    paymentId = Column(String, primary_key=True, index=True)
    billId = Column(String, nullable=False, index=True)
    amount = Column(Integer, nullable=False)
    paymentMode = Column(String, nullable=False)  # Cash, UPI, Credit Card, Cashless
    paymentDate = Column(String, nullable=False)

class InsuranceCompany(Base):
    __tablename__ = "insurance_companies"

    companyId = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    phone = Column(String, nullable=True)
    email = Column(String, nullable=True)
    cashlessAllowed = Column(Integer, default=1) # 1 for True, 0 for False

class InsuranceClaim(Base):
    __tablename__ = "insurance_claims"

    claimId = Column(String, primary_key=True, index=True)
    billId = Column(String, nullable=False, index=True)
    patientId = Column(String, nullable=False, index=True)
    companyName = Column(String, nullable=False)
    preAuthAmount = Column(Float, default=0.0)
    claimedAmount = Column(Float, default=0.0)
    approvedAmount = Column(Float, default=0.0)
    status = Column(String, default="Submitted")  # Submitted, Approved, Rejected
    trackingNumber = Column(String, nullable=True)
    approvedDate = Column(String, nullable=True)

class Discharge(Base):
    __tablename__ = "discharges"

    dischargeId = Column(String, primary_key=True, index=True)
    admissionId = Column(String, nullable=False, unique=True, index=True)
    summary = Column(Text, nullable=False)
    advice = Column(Text, nullable=False)
    followUpDate = Column(String, nullable=True)
    createdAt = Column(DateTime, default=datetime.datetime.utcnow)
