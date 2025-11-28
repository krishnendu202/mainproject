from django.db import models
from django.contrib.auth.models import User
class AdminStaff(models.Model):
    name = models.CharField(max_length=100)
    faculty_id = models.CharField(max_length=50, blank=True, null=True)  
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    grade = models.CharField(max_length=10)

    def __str__(self):
        return self.name
class profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    # Add more fields as required

    def __str__(self):
        return f"Profile of {self.user.username}"
# Create your models here.
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

# Custom user manager for Student
class StudentManager(BaseUserManager):
    def create_user(self, username, password=None, **extra_fields):
        if not username:
            raise ValueError("The Username must be set")
        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        return self.create_user(username, password, **extra_fields)


class Student(AbstractBaseUser):
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)  # This will be handled by AbstractBaseUser's set_password method

    name = models.CharField(max_length=255)
    reg_no = models.CharField(max_length=50, unique=True)
    branch_choices = [
        ('MCA S1', 'MCA Semester 1'),
        ('MCA S3', 'MCA Semester 3'),
    ]
    branch = models.CharField(max_length=10, choices=branch_choices)
    year_of_joining = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    phone_no = models.CharField(max_length=15)

    # Make sure you set the required fields
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = StudentManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['name', 'email', 'phone_no']  # Required fields for creating a user

    def __str__(self):
        return f"{self.name} ({self.reg_no})"
class Student_Registeration(models.Model):
    name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20)
    attendance = models.IntegerField()
    subject = models.CharField(max_length=100)
    # Add a 'branch' field if it's not present
    branch = models.CharField(max_length=100)  # Example field

    def __str__(self):
        return self.name
class Faculty(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subjects = models.ManyToManyField('Subject')  # Link faculty to subjects

    def __str__(self):
        return self.name
class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    branch_choices = [
        ('MCA S1', 'MCA Semester 1'),
        ('MCA S3', 'MCA Semester 3'),
    ]
    branch = models.CharField(max_length=10, choices=branch_choices)

    def __str__(self):
        return f"{self.name} ({self.branch})"
from datetime import date
from django.db import models

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    date = models.DateField()
    faculty = models.ForeignKey(Faculty, on_delete=models.SET_NULL, null=True)  # Faculty who marked attendance
    hour_no = models.IntegerField(default=1)  # Default hour number
    status = models.CharField(max_length=10, choices=[('Present', 'Present'), ('Absent', 'Absent')], default='Absent')  # Status options
class StudentFeedback(models.Model):
    student_name = models.CharField(max_length=100)
    feedback_text = models.TextField()
    rating = models.IntegerField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.rating}⭐"