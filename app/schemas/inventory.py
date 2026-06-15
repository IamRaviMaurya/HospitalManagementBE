from pydantic import BaseModel
from typing import Optional, List

# Medicine
class MedicineBase(BaseModel):
    name: str
    category: str
    price: int
    stock: int
    batchNumber: str
    expiryDate: str

class MedicineCreate(MedicineBase):
    medicineId: Optional[str] = None

class MedicineResponse(MedicineBase):
    medicineId: str

    class Config:
        from_attributes = True

# PharmacySale
class PharmacySaleItemSchema(BaseModel):
    medicineId: str
    name: str
    price: int
    qty: int

class PharmacySaleBase(BaseModel):
    patientId: Optional[str] = None
    date: str
    totalAmount: int
    paidAmount: int
    status: Optional[str] = "Paid"

class PharmacySaleCreate(PharmacySaleBase):
    saleId: Optional[str] = None
    items: List[PharmacySaleItemSchema]

class PharmacySaleResponse(PharmacySaleBase):
    saleId: str

    class Config:
        from_attributes = True

# PharmacyPurchase
class PharmacyPurchaseBase(BaseModel):
    supplierName: str
    date: str
    totalAmount: int
    status: Optional[str] = "Received"

class PharmacyPurchaseCreate(PharmacyPurchaseBase):
    purchaseId: Optional[str] = None

class PharmacyPurchaseResponse(PharmacyPurchaseBase):
    purchaseId: str

    class Config:
        from_attributes = True

# InventoryItem
class InventoryItemBase(BaseModel):
    name: str
    category: str
    stock: int
    unit: str
    reorderLevel: int

class InventoryItemCreate(InventoryItemBase):
    itemId: Optional[str] = None

class InventoryItemResponse(InventoryItemBase):
    itemId: str

    class Config:
        from_attributes = True

# InventoryTransaction
class InventoryTransactionBase(BaseModel):
    itemId: str
    type: str  # Purchase, Issue, Return
    quantity: int
    date: str
    remark: Optional[str] = None

class InventoryTransactionCreate(InventoryTransactionBase):
    txnId: Optional[str] = None

class InventoryTransactionResponse(InventoryTransactionBase):
    txnId: str

    class Config:
        from_attributes = True

# Ambulance
class AmbulanceBase(BaseModel):
    vehicleNumber: str
    driverName: str
    mobile: str
    type: str

class AmbulanceCreate(AmbulanceBase):
    ambulanceId: Optional[str] = None

class AmbulanceResponse(AmbulanceBase):
    ambulanceId: str
    status: str

    class Config:
        from_attributes = True

# AmbulanceTrip
class AmbulanceTripBase(BaseModel):
    ambulanceId: str
    patientName: str
    destination: str
    date: str
    startTime: str

class AmbulanceTripCreate(AmbulanceTripBase):
    tripId: Optional[str] = None

class AmbulanceTripResponse(AmbulanceTripBase):
    tripId: str
    status: str

    class Config:
        from_attributes = True
