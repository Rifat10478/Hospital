from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):

    ROLE_CHOICES = (
        ('admin','Admin'),
        ('doctor','Doctor'),
        ('patient','Patient'),
        ('receptionist','Receptionist')
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'

    REQUIRED_FIELDS = ['username']

class Department(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField()

    def __str__(self):
        return self.name
    
class Doctor(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

    specialization = models.CharField(max_length=100)

    phone = models.CharField(max_length=20)

    experience = models.PositiveIntegerField()

    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username
    
class Patient(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    age = models.PositiveIntegerField()

    gender = models.CharField(max_length=20)

    blood_group = models.CharField(max_length=10)

    address = models.TextField()

    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.user.username
    
class Appointment(models.Model):

    STATUS_CHOICES = (
        ('scheduled','Scheduled'),
        ('completed','Completed'),
        ('cancelled','Cancelled')
    )

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE
    )

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE
    )

    appointment_date = models.DateTimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES
    )

    created_at = models.DateTimeField(auto_now_add=True)

class Prescription(models.Model):

    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE
    )

    diagnosis = models.TextField()

    notes = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

class Medicine(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField()

    unit = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
class PrescriptionMedicine(models.Model):

    prescription = models.ForeignKey(
        Prescription,
        on_delete=models.CASCADE
    )

    medicine = models.ForeignKey(
        Medicine,
        on_delete=models.CASCADE
    )

    dosage = models.CharField(max_length=100)

    duration = models.CharField(max_length=100)

class Bill(models.Model):

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    paid = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)