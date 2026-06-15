from sqlalchemy import Column, String, Integer, Float, DateTime, Text
from app.database import Base
import datetime

class Medicine(Base):
    __tablename__ = "medicines"

    medicineId = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    category = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    stock = Column(Integer, default=0)
    batchNumber = Column(String, nullable=False)
    expiryDate = Column(String, nullable=False)

class PharmacySale(Base):
    __tablename__ = "pharmacy_sales"

    saleId = Column(String, primary_key=True, index=True)
    patientId = Column(String, nullable=True, index=True)
    date = Column(String, nullable=False)
    totalAmount = Column(Integer, nullable=False)
    paidAmount = Column(Integer, nullable=False)
    status = Column(String, default="Paid")

class PharmacySaleItem(Base):
    __tablename__ = "pharmacy_sale_items"

    itemId = Column(String, primary_key=True, index=True)
    saleId = Column(String, nullable=False, index=True)
    medicineId = Column(String, nullable=False)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    qty = Column(Integer, nullable=False)

class PharmacyPurchase(Base):
    __tablename__ = "pharmacy_purchases"

    purchaseId = Column(String, primary_key=True, index=True)
    supplierName = Column(String, nullable=False)
    date = Column(String, nullable=False)
    totalAmount = Column(Integer, nullable=False)
    status = Column(String, default="Received")

class InventoryItem(Base):
    __tablename__ = "inventory_items"

    itemId = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    stock = Column(Integer, default=0)
    unit = Column(String, nullable=False)  # Boxes, Bottles, Pieces
    reorderLevel = Column(Integer, default=10)

class InventoryTransaction(Base):
    __tablename__ = "inventory_transactions"

    txnId = Column(String, primary_key=True, index=True)
    itemId = Column(String, nullable=False, index=True)
    type = Column(String, nullable=False)  # Purchase, Issue, Return
    quantity = Column(Integer, nullable=False)
    date = Column(String, nullable=False)
    remark = Column(String, nullable=True)

class Ambulance(Base):
    __tablename__ = "ambulances"

    ambulanceId = Column(String, primary_key=True, index=True)
    vehicleNumber = Column(String, nullable=False, unique=True)
    driverName = Column(String, nullable=False)
    mobile = Column(String, nullable=False)
    status = Column(String, default="Available")  # Available, Dispatched, Maintenance
    type = Column(String, nullable=False)  # BLS, ACLS

class AmbulanceTrip(Base):
    __tablename__ = "ambulance_trips"

    tripId = Column(String, primary_key=True, index=True)
    ambulanceId = Column(String, nullable=False, index=True)
    patientName = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    date = Column(String, nullable=False)
    startTime = Column(String, nullable=False)
    status = Column(String, default="Ongoing")  # Ongoing, Completed
