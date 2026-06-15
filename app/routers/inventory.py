from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.inventory import Medicine, PharmacySale, PharmacySaleItem, PharmacyPurchase, InventoryItem, InventoryTransaction, Ambulance, AmbulanceTrip
from app.schemas.inventory import (
    MedicineCreate, MedicineResponse,
    PharmacySaleCreate, PharmacySaleResponse,
    PharmacyPurchaseCreate, PharmacyPurchaseResponse,
    InventoryItemCreate, InventoryItemResponse,
    InventoryTransactionCreate, InventoryTransactionResponse,
    AmbulanceCreate, AmbulanceResponse,
    AmbulanceTripCreate, AmbulanceTripResponse
)
from typing import List
import datetime

router = APIRouter(prefix="/api", tags=["Logistics & Stores Operations"])

# Medicines
@router.post("/medicines", response_model=MedicineResponse)
def add_medicine(medicine: MedicineCreate, db: Session = Depends(get_db)):
    med_id = medicine.medicineId or f"MED{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    existing = db.query(Medicine).filter(Medicine.medicineId == med_id).first()
    if existing:
        existing.stock += medicine.stock
        db.commit()
        db.refresh(existing)
        return existing

    db_med = Medicine(
        medicineId=med_id,
        name=medicine.name,
        category=medicine.category,
        price=medicine.price,
        stock=medicine.stock,
        batchNumber=medicine.batchNumber,
        expiryDate=medicine.expiryDate
    )
    db.add(db_med)
    db.commit()
    db.refresh(db_med)
    return db_med

@router.get("/medicines", response_model=List[MedicineResponse])
def get_medicines(db: Session = Depends(get_db)):
    return db.query(Medicine).all()

# Pharmacy Sales
@router.post("/pharmacy-sales", response_model=PharmacySaleResponse)
def process_pharmacy_sale(sale: PharmacySaleCreate, db: Session = Depends(get_db)):
    sale_id = sale.saleId or f"PS{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    db_sale = PharmacySale(
        saleId=sale_id,
        patientId=sale.patientId,
        date=sale.date,
        totalAmount=sale.totalAmount,
        paidAmount=sale.paidAmount,
        status=sale.status
    )
    db.add(db_sale)

    # Process items and deduct stock
    for item in sale.items:
        med = db.query(Medicine).filter(Medicine.medicineId == item.medicineId).first()
        if not med:
            raise HTTPException(status_code=404, detail=f"Medicine {item.name} not found in database stock.")
        if med.stock < item.qty:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for {item.name}. Available: {med.stock}")

        med.stock -= item.qty
        
        db_item = PharmacySaleItem(
            itemId=f"PSI{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}{item.medicineId}",
            saleId=sale_id,
            medicineId=item.medicineId,
            name=item.name,
            price=item.price,
            qty=item.qty
        )
        db.add(db_item)

    db.commit()
    db.refresh(db_sale)
    return db_sale

# Warehouse Inventory
@router.post("/inventory-items", response_model=InventoryItemResponse)
def create_inventory_item(item: InventoryItemCreate, db: Session = Depends(get_db)):
    item_id = item.itemId or f"INV{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_item = InventoryItem(
        itemId=item_id,
        name=item.name,
        category=item.category,
        stock=item.stock,
        unit=item.unit,
        reorderLevel=item.reorderLevel
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/inventory-items", response_model=List[InventoryItemResponse])
def get_inventory_items(db: Session = Depends(get_db)):
    return db.query(InventoryItem).all()

@router.post("/inventory-transactions", response_model=InventoryTransactionResponse)
def post_inventory_transaction(txn: InventoryTransactionCreate, db: Session = Depends(get_db)):
    txn_id = txn.txnId or f"TXN{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    item = db.query(InventoryItem).filter(InventoryItem.itemId == txn.itemId).first()
    if not item:
        raise HTTPException(status_code=404, detail="Inventory asset item not found.")

    if txn.type == "Issue":
        if item.stock < txn.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient inventory stock. Available: {item.stock} {item.unit}")
        item.stock -= txn.quantity
    elif txn.type in ["Purchase", "Return"]:
        item.stock += txn.quantity

    db_txn = InventoryTransaction(
        txnId=txn_id,
        itemId=txn.itemId,
        type=txn.type,
        quantity=txn.quantity,
        date=txn.date,
        remark=txn.remark
    )
    db.add(db_txn)
    db.commit()
    db.refresh(db_txn)
    return db_txn

# Ambulances
@router.post("/ambulances", response_model=AmbulanceResponse)
def create_ambulance(amb: AmbulanceCreate, db: Session = Depends(get_db)):
    amb_id = amb.ambulanceId or f"AMB{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_amb = Ambulance(
        ambulanceId=amb_id,
        vehicleNumber=amb.vehicleNumber,
        driverName=amb.driverName,
        mobile=amb.mobile,
        type=amb.type,
        status="Available"
    )
    db.add(db_amb)
    db.commit()
    db.refresh(db_amb)
    return db_amb

@router.get("/ambulances", response_model=List[AmbulanceResponse])
def get_ambulances(db: Session = Depends(get_db)):
    return db.query(Ambulance).all()

@router.post("/ambulance-trips", response_model=AmbulanceTripResponse)
def dispatch_ambulance(trip: AmbulanceTripCreate, db: Session = Depends(get_db)):
    trip_id = trip.tripId or f"TRP{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    
    amb = db.query(Ambulance).filter(Ambulance.ambulanceId == trip.ambulanceId).first()
    if not amb:
        raise HTTPException(status_code=404, detail="Ambulance not found in fleet.")
    if amb.status != "Available":
         raise HTTPException(status_code=400, detail="Ambulance vehicle is currently unavailable (dispatched or maintenance).")

    amb.status = "Dispatched"
    
    db_trip = AmbulanceTrip(
        tripId=trip_id,
        ambulanceId=trip.ambulanceId,
        patientName=trip.patientName,
        destination=trip.destination,
        date=trip.date,
        startTime=trip.startTime,
        status="Ongoing"
    )
    db.add(db_trip)
    db.commit()
    db.refresh(db_trip)
    return db_trip

@router.put("/ambulance-trips/{trip_id}/complete", response_model=AmbulanceTripResponse)
def complete_ambulance_trip(trip_id: str, db: Session = Depends(get_db)):
    trip = db.query(AmbulanceTrip).filter(AmbulanceTrip.tripId == trip_id).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip log not found.")
        
    trip.status = "Completed"
    amb = db.query(Ambulance).filter(Ambulance.ambulanceId == trip.ambulanceId).first()
    if amb:
        amb.status = "Available"
        
    db.commit()
    db.refresh(trip)
    return trip

# Pharmacy Purchases
@router.post("/pharmacy-purchases", response_model=PharmacyPurchaseResponse)
def create_pharmacy_purchase(pur: PharmacyPurchaseCreate, db: Session = Depends(get_db)):
    p_id = pur.purchaseId or f"PP{int(datetime.datetime.now().timestamp() * 1000) % 1000:03d}"
    db_pur = PharmacyPurchase(
        purchaseId=p_id,
        supplierName=pur.supplierName,
        date=pur.date,
        totalAmount=pur.totalAmount,
        status=pur.status or "Received"
    )
    db.add(db_pur)
    db.commit()
    db.refresh(db_pur)
    return db_pur

@router.get("/pharmacy-purchases", response_model=List[PharmacyPurchaseResponse])
def get_pharmacy_purchases(db: Session = Depends(get_db)):
    return db.query(PharmacyPurchase).all()
