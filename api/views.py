from django.shortcuts import render
from rest_framework import viewsets
from .models import *
from .serializers import *
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend

# Create your views here.

class DoctorViewSet(viewsets.ModelViewSet):

    queryset = Doctor.objects.all()

    serializer_class = DoctorSerializer


class PatientViewSet(viewsets.ModelViewSet):

    queryset = Patient.objects.all()

    serializer_class = PatientSerializer


class AppointmentViewSet(viewsets.ModelViewSet):

    queryset = Appointment.objects.all()

    serializer_class = AppointmentSerializer

    filter_backends = [DjangoFilterBackend]

    filterset_fields = [
        'doctor',
        'patient',
        'appointment_date'
    ]


class PrescriptionViewSet(viewsets.ModelViewSet):

    queryset = Prescription.objects.all()

    serializer_class = PrescriptionSerializer



class MedicineViewSet(viewsets.ModelViewSet):

    queryset = Medicine.objects.all()

    serializer_class = MedicineSerializer

    filter_backends = [SearchFilter]

    search_fields = ['name']


class BillViewSet(viewsets.ModelViewSet):

    queryset = Bill.objects.all()

    serializer_class = BillSerializer


