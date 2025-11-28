from django.db import models
from django.contrib.auth.models import User

class AdminUser(models.Model):
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)  # Store a hashed password for security

    def __str__(self):  # Fix: Corrected method name
        return self.username

class Admin(models.Model):
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=255)  # Store hashed password
    email = models.EmailField(unique=True)

    def __str__(self):  # Fix: Corrected method name
        return self.username

class Student(models.Model):
    name = models.CharField(max_length=255)
    attendance = models.IntegerField(default=0)  # Change as needed

    def __str__(self):
        return self.name

class Student_Registration(models.Model):
    name = models.CharField(max_length=255)
    student_id = models.CharField(max_length=100)
    branch = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    attendance = models.IntegerField(default=0)

    def __str__(self):
        return self.name
class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10)
    # Add any other fields as necessary

class Student_Registeration(models.Model):
    student_name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20)
    # Add any other fields as necessary
