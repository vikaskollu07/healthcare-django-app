from django.db import models
from django.contrib.auth.models import User


# ===============================
# Healthcare Data
# ===============================
class HealthcareRecord(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    gender = models.CharField(max_length=20)
    blood_type = models.CharField(max_length=10)
    medical_condition = models.CharField(max_length=255)
    admission_date = models.DateField()
    doctor = models.CharField(max_length=200)
    hospital = models.CharField(max_length=200)
    insurance_provider = models.CharField(max_length=200)
    billing_amount = models.FloatField()
    room_number = models.CharField(max_length=20)
    admission_type = models.CharField(max_length=100)
    discharge_date = models.DateField()
    medication = models.CharField(max_length=255)
    test_results = models.CharField(max_length=255)

    def __str__(self):
        return self.name


# ===============================
# User Profile (Role System)
# ===============================
class Profile(models.Model):
    ROLE_CHOICES = (
        ('PATIENT', 'Patient'),
        ('ADMIN', 'Admin'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='PATIENT')
    phone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.user.username


# ===============================
# Claim System
# ===============================
class Claim(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    description = models.TextField()
    amount = models.FloatField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.username} - {self.status}"
