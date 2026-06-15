# Central API Routers Registration
from .patients import router as patients_router
from .appointments import router as appointments_router
from .clinical import router as clinical_router
from .billing import router as billing_router
from .inventory import router as inventory_router
from .admin import router as admin_router
