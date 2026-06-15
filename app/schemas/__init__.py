# Central Pydantic Schema Registration
from .patient import PatientCreate, PatientResponse, AdmissionCreate, AdmissionResponse
from .clinical import (
    DoctorCreate, DoctorResponse, DepartmentCreate, DepartmentResponse,
    AppointmentCreate, AppointmentResponse, ConsultationCreate, ConsultationResponse,
    PrescriptionCreate, PrescriptionResponse, PrescriptionItemCreate, PrescriptionItemResponse,
    LabTestCreate, LabTestResponse, RadiologyScanCreate, RadiologyScanResponse,
    LabOrderCreate, LabOrderResponse, LabOrderItemCreate, LabOrderItemResponse,
    RadiologyOrderCreate, RadiologyOrderResponse, SurgeryCreate, SurgeryResponse,
    OperationTheatreCreate, OperationTheatreResponse
)
from .billing import (
    RoomCreate, RoomResponse, BedCreate, BedResponse, BedAllocationCreate, BedAllocationResponse,
    BillCreate, BillResponse, BillItemCreate, BillItemResponse, PaymentCreate, PaymentResponse,
    InsuranceCompanyCreate, InsuranceCompanyResponse, InsuranceClaimCreate, InsuranceClaimResponse,
    DischargeCreate, DischargeResponse
)
from .admin import (
    EmployeeCreate, EmployeeResponse, AttendanceLogCreate, AttendanceLogResponse,
    LeaveRequestCreate, LeaveRequestResponse, AuditLogCreate, AuditLogResponse,
    NursingNoteCreate, NursingNoteResponse, PatientVitalCreate, PatientVitalResponse,
    MedicineAdministrationCreate, MedicineAdministrationResponse, DoctorRoundCreate, DoctorRoundResponse
)
from .inventory import (
    MedicineCreate, MedicineResponse, PharmacySaleCreate, PharmacySaleResponse,
    PharmacyPurchaseCreate, PharmacyPurchaseResponse, InventoryItemCreate, InventoryItemResponse,
    InventoryTransactionCreate, InventoryTransactionResponse, AmbulanceCreate, AmbulanceResponse,
    AmbulanceTripCreate, AmbulanceTripResponse
)
