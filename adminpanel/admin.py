from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Admin, Student, Student_Registration  # Add all your models

admin.site.register(Admin)
admin.site.register(Student)
admin.site.register(Student_Registration)
