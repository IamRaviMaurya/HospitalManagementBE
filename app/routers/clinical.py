from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.clinical import Consultation, Prescription, PrescriptionItem, LabOrder, LabOrderItem, LabTest, RadiologyScan, RadiologyOrder, Surgery, OperationTheatre
from app.models.admin import DoctorRound
from app.models.billing import Bill, BillItem
from app.schemas.clinical import (
    ConsultationCreate, ConsultationResponse,
    PrescriptionCreate, PrescriptionResponse, PrescriptionItemCreate, PrescriptionItemResponse,
    LabOrderCreate, LabOrderResponse, LabOrderItemResponse,
    RadiologyOrderCreate, RadiologyOrderResponse,
    SurgeryCreate, SurgeryResponse,
    LabTestCreate, LabTestResponse,
    RadiologyScanCreate, RadiologyScanResponse,
    OperationTheatreCreate, OperationTheatreResponse
)
from app.schemas.admin import DoctorRoundCreate, DoctorRoundResponse
from typing import List
import datetime

router = APIRouter(prefix="/api", tags=["Clinical Desk Operations"])

# OPD Consultations
@router.post("/consultations", response_model=ConsultationResponse)
def create_consultation(consultation: ConsultationCreate, db: Session = Depends(get_db)):
    c_id = consultation.consultationId or f"C{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_c = Consultation(
        consultationId=c_id,
        patientId=consultation.patientId,
        doctorId=consultation.doctorId,
        appointmentId=consultation.appointmentId,
        symptoms=consultation.symptoms,
        diagnosis=consultation.diagnosis,
        notes=consultation.notes,
        bp=consultation.bp,
        pulse=consultation.pulse,
        temp=consultation.temp,
        spo2=consultation.spo2,
        followUpDate=consultation.followUpDate
    )
    db.add(db_c)
    db.commit()
    db.refresh(db_c)
    return db_c

@router.get("/consultations", response_model=List[ConsultationResponse])
def get_consultations(db: Session = Depends(get_db)):
    return db.query(Consultation).all()

# Prescriptions
@router.post("/prescriptions", response_model=PrescriptionResponse)
def create_prescription(prescription: PrescriptionCreate, db: Session = Depends(get_db)):
    rx_id = prescription.prescriptionId or f"RX{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_rx = Prescription(
        prescriptionId=rx_id,
        consultationId=prescription.consultationId,
        patientId=prescription.patientId,
        doctorId=prescription.doctorId
    )
    db.add(db_rx)
    db.commit()
    db.refresh(db_rx)
    return db_rx

@router.get("/prescriptions", response_model=List[PrescriptionResponse])
def get_prescriptions(db: Session = Depends(get_db)):
    return db.query(Prescription).all()

@router.post("/prescription-items", response_model=PrescriptionItemResponse)
def add_prescription_item(item: PrescriptionItemCreate, db: Session = Depends(get_db)):
    item_id = f"RXI{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_item = PrescriptionItem(
        itemId=item_id,
        prescriptionId=item.prescriptionId,
        medicineName=item.medicineName,
        dosage=item.dosage,
        frequency=item.frequency,
        days=item.days,
        instructions=item.instructions
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/prescription-items", response_model=List[PrescriptionItemResponse])
def get_prescription_items(prescription_id: str, db: Session = Depends(get_db)):
    return db.query(PrescriptionItem).filter(PrescriptionItem.prescriptionId == prescription_id).all()

# Lab LIS
@router.post("/lab-orders", response_model=LabOrderResponse)
def create_lab_order(order: LabOrderCreate, db: Session = Depends(get_db)):
    lo_id = order.labOrderId or f"LO{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_order = LabOrder(
        labOrderId=lo_id,
        patientId=order.patientId,
        doctorId=order.doctorId,
        orderDate=order.orderDate,
        status="Ordered"
    )
    db.add(db_order)

    # Insert items
    for t_id in order.testIds:
        test = db.query(LabTest).filter(LabTest.testId == t_id).first()
        db_item = LabOrderItem(
            itemId=f"LOI{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}{t_id}",
            labOrderId=lo_id,
            testId=t_id,
            normalRange=f"Ref range config for {t_id}",
            status="Pending"
        )
        db.add(db_item)

    db.commit()
    db.refresh(db_order)
    return db_order

@router.get("/lab-orders", response_model=List[LabOrderResponse])
def get_lab_orders(db: Session = Depends(get_db)):
    return db.query(LabOrder).all()

@router.put("/lab-orders/{lo_id}/collect", response_model=LabOrderResponse)
def collect_lab_sample(lo_id: str, db: Session = Depends(get_db)):
    order = db.query(LabOrder).filter(LabOrder.labOrderId == lo_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Lab order not found.")
    order.sampleCollected = True
    order.sampleCollectedAt = datetime.datetime.now().isoformat()
    order.status = "Sample Collected"
    db.commit()
    db.refresh(order)
    return order

# Radiology RIS
@router.post("/radiology-orders", response_model=RadiologyOrderResponse)
def create_radiology_order(order: RadiologyOrderCreate, db: Session = Depends(get_db)):
    ro_id = order.radiologyOrderId or f"RO{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_order = RadiologyOrder(
        radiologyOrderId=ro_id,
        patientId=order.patientId,
        doctorId=order.doctorId,
        scanId=order.scanId,
        orderDate=order.orderDate,
        status="Ordered"
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

@router.get("/radiology-orders", response_model=List[RadiologyOrderResponse])
def get_radiology_orders(db: Session = Depends(get_db)):
    return db.query(RadiologyOrder).all()

# Surgeries OT
@router.post("/surgeries", response_model=SurgeryResponse)
def schedule_surgery(surgery: SurgeryCreate, db: Session = Depends(get_db)):
    s_id = surgery.surgeryId or f"SRG{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_srg = Surgery(
        surgeryId=s_id,
        admissionId=surgery.admissionId,
        patientId=surgery.patientId,
        surgeryName=surgery.surgeryName,
        surgeonId=surgery.surgeonId,
        assistantDoctor=surgery.assistantDoctor,
        otRoom=surgery.otRoom,
        scheduledDate=surgery.scheduledDate,
        scheduledTime=surgery.scheduledTime,
        status="Scheduled"
      )
    db.add(db_srg)
    db.commit()
    db.refresh(db_srg)
    return db_srg

@router.get("/surgeries", response_model=List[SurgeryResponse])
def get_surgeries(db: Session = Depends(get_db)):
    return db.query(Surgery).all()

# Doctor Rounds
@router.post("/doctor-rounds", response_model=DoctorRoundResponse)
def record_doctor_round(round_entry: DoctorRoundCreate, db: Session = Depends(get_db)):
    round_id = f"RND{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_round = DoctorRound(
        roundId=round_id,
        admissionId=round_entry.admissionId,
        doctorId=round_entry.doctorId,
        roundNotes=round_entry.roundNotes,
        progressStatus=round_entry.progressStatus,
        createdAt=round_entry.createdAt
    )
    db.add(db_round)
    db.commit()
    db.refresh(db_round)
    return db_round

@router.get("/doctor-rounds", response_model=List[DoctorRoundResponse])
def get_doctor_rounds(db: Session = Depends(get_db)):
    return db.query(DoctorRound).all()

# Lab Tests
@router.post("/lab-tests", response_model=LabTestResponse)
def create_lab_test(test: LabTestCreate, db: Session = Depends(get_db)):
    t_id = test.testId or f"LT{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_test = LabTest(
        testId=t_id,
        testName=test.testName,
        price=test.price
    )
    db.add(db_test)
    db.commit()
    db.refresh(db_test)
    return db_test

@router.get("/lab-tests", response_model=List[LabTestResponse])
def get_lab_tests(db: Session = Depends(get_db)):
    return db.query(LabTest).all()

# Radiology Scans
@router.post("/radiology-scans", response_model=RadiologyScanResponse)
def create_radiology_scan(scan: RadiologyScanCreate, db: Session = Depends(get_db)):
    s_id = scan.scanId or f"RS{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_scan = RadiologyScan(
        scanId=s_id,
        name=scan.name,
        price=scan.price,
        category=scan.category
    )
    db.add(db_scan)
    db.commit()
    db.refresh(db_scan)
    return db_scan

@router.get("/radiology-scans", response_model=List[RadiologyScanResponse])
def get_radiology_scans(db: Session = Depends(get_db)):
    return db.query(RadiologyScan).all()

# Operation Theatres
@router.post("/operation-theatres", response_model=OperationTheatreResponse)
def create_operation_theatre(ot: OperationTheatreCreate, db: Session = Depends(get_db)):
    ot_id = ot.otId or f"OT{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_ot = OperationTheatre(
        otId=ot_id,
        name=ot.name,
        status="Available"
    )
    db.add(db_ot)
    db.commit()
    db.refresh(db_ot)
    return db_ot

@router.get("/operation-theatres", response_model=List[OperationTheatreResponse])
def get_operation_theatres(db: Session = Depends(get_db)):
    return db.query(OperationTheatre).all()
