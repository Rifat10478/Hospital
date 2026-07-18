from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import *

router = DefaultRouter()

router.register('doctors', DoctorViewSet)
router.register('patients', PatientViewSet)
router.register('appointments', AppointmentViewSet)
router.register('prescriptions', PrescriptionViewSet)
router.register('medicines', MedicineViewSet)
router.register('bills', BillViewSet)

urlpatterns = [
    path('', include(router.urls)),
]