from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import engine, SessionLocal, Base

# Import ORM models to trigger metadata creation
from app.models import Base

# Import Routers
from app.routers import (
    patients_router,
    appointments_router,
    clinical_router,
    billing_router,
    inventory_router,
    admin_router
)

# Initialize database schemas
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

# Set up CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Attach routers
app.include_router(patients_router)
app.include_router(appointments_router)
app.include_router(clinical_router)
app.include_router(billing_router)
app.include_router(inventory_router)
app.include_router(admin_router)

@app.get("/")
def read_root():
    return {
        "status": "Healthy",
        "project": settings.PROJECT_NAME,
        "api_documentation": "/docs"
    }

# ─── Database Seed Data Helper ──────────────────────────────────────────────
def seed_database_defaults():
    db = SessionLocal()
    try:
        from app.models.clinical import Doctor, Department, LabTest, RadiologyScan, OperationTheatre
        from app.models.billing import Room, Bed, InsuranceCompany
        from app.models.inventory import Medicine, InventoryItem
        from app.models.admin import Employee

        # 1. Seed Departments
        if db.query(Department).count() == 0:
            depts = [
                Department(deptId="DEP01", name="Cardiology", floor="1st Floor", head="Dr. Anand Mishra"),
                Department(deptId="DEP02", name="Obstetrics & Gynaecology", floor="2nd Floor", head="Dr. Priya Gupta"),
                Department(deptId="DEP03", name="Pediatrics", floor="1st Floor", head="Dr. Sanjay Varma"),
                Department(deptId="DEP04", name="General Medicine", floor="Ground Floor", head="Dr. Ritu Singh"),
            ]
            db.add_all(depts)

        # 2. Seed Doctors
        if db.query(Doctor).count() == 0:
            docs = [
                Doctor(doctorId="D001", firstName="Anand", lastName="Mishra", specialization="Cardiologist", mobile="9911223344", consultationFee=500, department="Cardiology"),
                Doctor(doctorId="D002", firstName="Priya", lastName="Gupta", specialization="Gynaecologist", mobile="9922334455", consultationFee=400, department="Obstetrics & Gynaecology"),
                Doctor(doctorId="D003", firstName="Sanjay", lastName="Varma", specialization="Pediatrician", mobile="9933445566", consultationFee=300, department="Pediatrics"),
                Doctor(doctorId="D004", firstName="Ritu", lastName="Singh", specialization="General Physician", mobile="9944556677", consultationFee=300, department="General Medicine"),
            ]
            db.add_all(docs)

        # 3. Seed Rooms & Beds
        if db.query(Room).count() == 0:
            rooms = [
                Room(roomId="R001", roomNumber="101", roomType="General", chargesPerDay=500, floor="1st Floor", wardName="General Ward A"),
                Room(roomId="R002", roomNumber="102", roomType="Private", chargesPerDay=1500, floor="1st Floor", wardName="Private Deluxe B"),
                Room(roomId="R003", roomNumber="201", roomType="ICU", chargesPerDay=3000, floor="2nd Floor", wardName="ICU Ward 1"),
                Room(roomId="R004", roomNumber="202", roomType="General", chargesPerDay=500, floor="2nd Floor", wardName="General Ward B"),
            ]
            db.add_all(rooms)
            db.commit()

            # Seed beds matching rooms
            beds = [
                Bed(bedId="B001", roomId="R001", bedNumber="101-A", status="Available"),
                Bed(bedId="B002", roomId="R001", bedNumber="101-B", status="Available"),
                Bed(bedId="B003", roomId="R002", bedNumber="102-A", status="Available"),
                Bed(bedId="B004", roomId="R003", bedNumber="201-A", status="Available"),
                Bed(bedId="B005", roomId="R003", bedNumber="201-B", status="Available"),
                Bed(bedId="B006", roomId="R004", bedNumber="202-A", status="Available"),
            ]
            db.add_all(beds)

        # 4. Seed Lab Tests
        if db.query(LabTest).count() == 0:
            tests = [
                LabTest(testId="LT001", testName="Complete Blood Count (CBC)", price=250),
                LabTest(testId="LT002", testName="Electrocardiogram (ECG)", price=450),
                LabTest(testId="LT003", testName="Lipid Profile", price=600),
                LabTest(testId="LT004", testName="Kidney Function Test (KFT)", price=750),
            ]
            db.add_all(tests)

        # 5. Seed Radiology Scans
        if db.query(RadiologyScan).count() == 0:
            scans = [
                RadiologyScan(scanId="RS001", name="Chest X-Ray", price=500, category="X-Ray"),
                RadiologyScan(scanId="RS002", name="Abdomen Ultrasound", price=1200, category="Ultrasound"),
                RadiologyScan(scanId="RS003", name="Head CT Scan", price=3500, category="CT Scan"),
            ]
            db.add_all(scans)

        # 6. Seed Medicines
        if db.query(Medicine).count() == 0:
            meds = [
                Medicine(medicineId="MED001", name="Aspirin 75mg", category="Cardiovascular", price=5, stock=500, batchNumber="ASP9982", expiryDate="2027-12-31"),
                Medicine(medicineId="MED002", name="Atorvastatin 10mg", category="Statins", price=12, stock=350, batchNumber="ATV4412", expiryDate="2027-08-15"),
                Medicine(medicineId="MED003", name="Paracetamol 500mg", category="Analgesics", price=2, stock=1200, batchNumber="PCM5501", expiryDate="2028-03-20"),
            ]
            db.add_all(meds)

        # 7. Seed General Inventory
        if db.query(InventoryItem).count() == 0:
            inv = [
                InventoryItem(itemId="INV001", name="Surgical Gloves (Box of 100)", category="Disposables", stock=45, unit="Boxes", reorderLevel=10),
                InventoryItem(itemId="INV002", name="Syringes 5ml (Box of 100)", category="Disposables", stock=30, unit="Boxes", reorderLevel=8),
                InventoryItem(itemId="INV003", name="Saline Bottles 500ml", category="Fluids", stock=150, unit="Bottles", reorderLevel=50),
            ]
            db.add_all(inv)

        # 8. Seed Insurance Companies
        if db.query(InsuranceCompany).count() == 0:
            ins = [
                InsuranceCompany(companyId="INS01", name="Star Health Insurance", phone="1800-425-2255", email="claims@starhealth.in", cashlessAllowed=1),
                InsuranceCompany(companyId="INS02", name="HDFC Ergo General Insurance", phone="1800-266-4444", email="hdfcergoclaims@hdfcergo.com", cashlessAllowed=1),
            ]
            db.add_all(ins)

        # 9. Seed Employees
        if db.query(Employee).count() == 0:
            emps = [
                Employee(employeeId="EMP001", name="Dr. Anand Mishra", role="Doctor", department="Cardiology", salary=150000, mobile="9911223344", status="Active"),
                Employee(employeeId="EMP002", name="Nurse Meena Kurian", role="Nurse", department="General Ward A", salary=35000, mobile="9845012987", status="Active"),
            ]
            db.add_all(emps)

        # 10. Seed OTs
        if db.query(OperationTheatre).count() == 0:
            ots = [
                OperationTheatre(otId="OT01", name="OT-01 (Major Cardiac)", status="Available"),
                OperationTheatre(otId="OT02", name="OT-02 (General Surgery)", status="Available"),
            ]
            db.add_all(ots)

        db.commit()
    finally:
        db.close()

# Run Seeding
seed_database_defaults()
