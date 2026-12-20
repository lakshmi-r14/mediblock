import datetime
from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Hospital(models.Model):
    Name=models.CharField(max_length=100)
    Email=models.CharField(max_length=100)
    Phone=models.CharField(max_length=100)
    Photo=models.CharField(max_length=100)
    Pin=models.CharField(max_length=100)
    Place=models.CharField(max_length=100)
    Post=models.CharField(max_length=100)
    District=models.CharField(max_length=100)
    EstablishmentYear=models.DateField()
    HospitalType=models.CharField(max_length=100)
    NABHAccreditationNo=models.CharField(max_length=100)
    NABHCertificate=models.CharField(max_length=400)
    status=models.CharField(max_length=100,default='')
    AUTHUSER=models.OneToOneField(User,on_delete=models.CASCADE)

class Department(models.Model):
    Name=models.CharField(max_length=100)
    HeadOfDepartment=models.CharField(max_length=100)
    Description =models.TextField()
    HOSPITAL=models.ForeignKey(Hospital,on_delete=models.CASCADE)








class Insurancecompany(models.Model):
    Name = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    Phone = models.CharField(max_length=100)
    Photo = models.CharField(max_length=400)
    Pin = models.CharField(max_length=100)
    Place = models.CharField(max_length=100)
    Post = models.CharField(max_length=100)
    IRDAI_certificate = models.CharField(max_length=400)
    registration_certificate = models.CharField(max_length=400)
    License_number = models.CharField(max_length=50)
    status=models.CharField(max_length=100,default='')
    District = models.CharField(max_length=100)
    AUTHUSER = models.OneToOneField(User, on_delete=models.CASCADE)


class Patient(models.Model):
    Name = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    Phone = models.CharField(max_length=100)
    Photo = models.CharField(max_length=500)
    Aadhar =models.CharField(max_length=100)
    Gender=models.CharField(max_length=100)
    Dob = models.DateField(default=datetime.datetime.now())
    Pin = models.CharField(max_length=100)
    Place = models.CharField(max_length=100)
    Post = models.CharField(max_length=100)
    District = models.CharField(max_length=100)
    AUTHUSER = models.OneToOneField(User, on_delete=models.CASCADE)

class Complaint(models.Model):
    Complaint= models.CharField(max_length=100)
    Reply= models.CharField(max_length=100)
    Status= models.CharField(max_length=100)
    Date= models.CharField(max_length=100)
    PATIENT= models.ForeignKey(Patient, on_delete=models.CASCADE)


class Review(models.Model):
    PATIENT = models.ForeignKey(Patient, on_delete=models.CASCADE)
    Review= models.CharField(max_length=100)
    Rating= models.CharField(max_length=100,default='')
    Date= models.CharField(max_length=100)
    INSURANCECOMPANY= models.ForeignKey( Insurancecompany, on_delete=models.CASCADE)

class Doctor(models.Model):
    Name = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    Phone = models.CharField(max_length=100)
    Photo = models.CharField(max_length=100)
    Qualification=models.CharField(max_length=100)
    Qualification_certificate=models.CharField(max_length=400)
    Specialisation =models.CharField(max_length=100)
    Experience=models.CharField(max_length=100)
    Gender=models.CharField(max_length=100)
    Dob=models.CharField(max_length=100)
    Pin = models.CharField(max_length=100)
    Place = models.CharField(max_length=100)
    Post = models.CharField(max_length=100)
    District = models.CharField(max_length=100)
    HOSPITAL=models.ForeignKey(Hospital,on_delete=models.CASCADE)
    DEPARTMENT=models.ForeignKey(Department,on_delete=models.CASCADE)

class Schedule(models.Model):
    From_time=models.CharField(max_length=100)
    To_time=models.CharField(max_length=100)
    Day=models.CharField(max_length=100)
    Date=models.CharField(max_length=100)
    DOCTOR=models.ForeignKey( Doctor, on_delete=models.CASCADE)

class Appointment(models.Model):
    PATIENT = models.ForeignKey(Patient, on_delete=models.CASCADE)
    Date=models.CharField(max_length=100)
    Status=models.CharField(max_length=100)
    SCHEDULE=models.ForeignKey( Schedule, on_delete=models.CASCADE)

class Policy(models.Model):
    Name=models.CharField(max_length=100)
    Purpose=models.TextField()
    Policy_code =models.CharField(max_length=100)
    Terms_and_conditions=models.CharField(max_length=400)
    Claim_date=models.CharField(max_length=100)
    Claim_amount=models.CharField(max_length=100)
    INSURANCECOMPANY=models.ForeignKey( Insurancecompany, on_delete=models.CASCADE)

class Request(models.Model):
    Date=models.CharField(max_length=100)
    Status=models.CharField(max_length=100)
    PATIENT = models.ForeignKey(Patient, on_delete=models.CASCADE)
    POLICY=models.ForeignKey( Policy, on_delete=models.CASCADE)








