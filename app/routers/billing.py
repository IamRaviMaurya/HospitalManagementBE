from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.billing import Room, Bed, Bill, BillItem, Payment, InsuranceClaim, Discharge, InsuranceCompany
from app.models.patient import Admission
from app.schemas.billing import (
    BillCreate, BillResponse,
    BillItemCreate, BillItemResponse,
    PaymentCreate, PaymentResponse,
    InsuranceClaimCreate, InsuranceClaimResponse,
    DischargeCreate, DischargeResponse,
    RoomCreate, RoomResponse,
    BedCreate, BedResponse,
    InsuranceCompanyCreate, InsuranceCompanyResponse
)
from typing import List
import datetime

router = APIRouter(prefix="/api", tags=["Billing & Accounts Operations"])

@router.post("/bills", response_model=BillResponse)
def create_bill(bill: BillCreate, db: Session = Depends(get_db)):
    bill_id = bill.billId or f"BILL{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    existing = db.query(Bill).filter(Bill.billId == bill_id).first()
    if existing:
        return existing

    db_bill = Bill(
        billId=bill_id,
        patientId=bill.patientId,
        admissionId=bill.admissionId,
        totalAmount=bill.totalAmount or 0,
        paidAmount=bill.paidAmount or 0,
        status=bill.status or "Pending"
    )
    db.add(db_bill)
    db.commit()
    db.refresh(db_bill)
    return db_bill

@router.get("/bills", response_model=List[BillResponse])
def get_bills(db: Session = Depends(get_db)):
    return db.query(Bill).all()

@router.post("/bill-items", response_model=BillItemResponse)
def create_bill_item(item: BillItemCreate, db: Session = Depends(get_db)):
    item_id = f"BI{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    # Verify bill exists
    bill = db.query(Bill).filter(Bill.billId == item.billId).first()
    if not bill:
        raise HTTPException(status_code=404, detail="Parent bill invoice not found.")

    db_item = BillItem(
        itemId=item_id,
        billId=item.billId,
        serviceType=item.serviceType,
        referenceId=item.referenceId,
        amount=item.amount
    )
    db.add(db_item)

    # Recalculate bill total amount
    bill.totalAmount = (bill.totalAmount or 0) + item.amount
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/bill-items", response_model=List[BillItemResponse])
def get_bill_items(bill_id: str, db: Session = Depends(get_db)):
    return db.query(BillItem).filter(BillItem.billId == bill_id).all()

@router.post("/payments", response_model=PaymentResponse)
def create_payment(payment: PaymentCreate, db: Session = Depends(get_db)):
    payment_id = payment.paymentId or f"PAY{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    # Verify bill exists
    bill = db.query(Bill).filter(Bill.billId == payment.billId).first()
    if not bill:
        raise HTTPException(status_code=404, detail="Parent bill invoice not found.")

    db_payment = Payment(
        paymentId=payment_id,
        billId=payment.billId,
        amount=payment.amount,
        paymentMode=payment.paymentMode,
        paymentDate=payment.paymentDate
    )
    db.add(db_payment)

    # Update paid amount on parent bill
    bill.paidAmount = (bill.paidAmount or 0) + payment.amount
    if bill.paidAmount >= bill.totalAmount:
        bill.status = "Paid"
        
    db.commit()
    db.refresh(db_payment)
    return db_payment

@router.get("/payments", response_model=List[PaymentResponse])
def get_payments(bill_id: str, db: Session = Depends(get_db)):
    return db.query(Payment).filter(Payment.billId == bill_id).all()

# Cashless claims
@router.post("/claims", response_model=InsuranceClaimResponse)
def create_insurance_claim(claim: InsuranceClaimCreate, db: Session = Depends(get_db)):
    claim_id = claim.claimId or f"CLM{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    db_claim = InsuranceClaim(
        claimId=claim_id,
        billId=claim.billId,
        patientId=claim.patientId,
        companyName=claim.companyName,
        preAuthAmount=claim.preAuthAmount,
        claimedAmount=claim.claimedAmount,
        approvedAmount=claim.approvedAmount,
        status=claim.status,
        trackingNumber=claim.trackingNumber
    )
    db.add(db_claim)
    db.commit()
    db.refresh(db_claim)
    return db_claim

@router.get("/claims", response_model=List[InsuranceClaimResponse])
def get_claims(db: Session = Depends(get_db)):
    return db.query(InsuranceClaim).all()

@router.put("/claims/{claim_id}/status", response_model=InsuranceClaimResponse)
def update_claim_status(claim_id: str, status: str, approvedAmount: float = 0.0, db: Session = Depends(get_db)):
    claim = db.query(InsuranceClaim).filter(InsuranceClaim.claimId == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Insurance claim record not found.")

    claim.status = status
    if status == "Approved":
        claim.approvedAmount = approvedAmount
        claim.approvedDate = datetime.datetime.now().isoformat()
    db.commit()
    db.refresh(claim)
    return claim

# Discharges
@router.post("/discharges", response_model=DischargeResponse)
def release_discharge(discharge: DischargeCreate, db: Session = Depends(get_db)):
    discharge_id = discharge.dischargeId or f"DIS{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    # Check if already discharged
    existing = db.query(Discharge).filter(Discharge.admissionId == discharge.admissionId).first()
    if existing:
        return existing

    db_dis = Discharge(
        dischargeId=discharge_id,
        admissionId=discharge.admissionId,
        summary=discharge.summary,
        advice=discharge.advice,
        followUpDate=discharge.followUpDate
    )
    db.add(db_dis)

    # Free the bed and set admission status
    adm = db.query(Admission).filter(Admission.admissionId == discharge.admissionId).first()
    if adm:
        adm.status = "Discharged"
        adm.dischargeDate = datetime.datetime.now().isoformat().slice(0, 10) if hasattr(datetime.datetime.now().isoformat(), 'slice') else datetime.datetime.now().isoformat()[:10]
        
        if adm.bedId:
            bed = db.query(Bed).filter(Bed.bedId == adm.bedId).first()
            if bed:
                bed.status = "Available"

    db.commit()
    db.refresh(db_dis)
    return db_dis

@router.get("/discharges", response_model=List[DischargeResponse])
def get_discharges(db: Session = Depends(get_db)):
    return db.query(Discharge).all()

# Rooms
@router.post("/rooms", response_model=RoomResponse)
def create_room(room: RoomCreate, db: Session = Depends(get_db)):
    r_id = room.roomId or f"R{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_room = Room(
        roomId=r_id,
        roomNumber=room.roomNumber,
        roomType=room.roomType,
        chargesPerDay=room.chargesPerDay,
        floor=room.floor,
        wardName=room.wardName,
        status="Available"
    )
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room

@router.get("/rooms", response_model=List[RoomResponse])
def get_rooms(db: Session = Depends(get_db)):
    return db.query(Room).all()

# Beds
@router.post("/beds", response_model=BedResponse)
def create_bed(bed: BedCreate, db: Session = Depends(get_db)):
    b_id = bed.bedId or f"B{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_bed = Bed(
        bedId=b_id,
        roomId=bed.roomId,
        bedNumber=bed.bedNumber,
        status="Available"
    )
    db.add(db_bed)
    db.commit()
    db.refresh(db_bed)
    return db_bed

@router.get("/beds", response_model=List[BedResponse])
def get_beds(db: Session = Depends(get_db)):
    return db.query(Bed).all()

# Insurance Companies
@router.post("/insurance-companies", response_model=InsuranceCompanyResponse)
def create_insurance_company(company: InsuranceCompanyCreate, db: Session = Depends(get_db)):
    c_id = company.companyId or f"INS{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_company = InsuranceCompany(
        companyId=c_id,
        name=company.name,
        phone=company.phone,
        email=company.email,
        cashlessAllowed=1
    )
    db.add(db_company)
    db.commit()
    db.refresh(db_company)
    return db_company

@router.get("/insurance-companies", response_model=List[InsuranceCompanyResponse])
def get_insurance_companies(db: Session = Depends(get_db)):
    return db.query(InsuranceCompany).all()
