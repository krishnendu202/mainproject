from django.contrib import admin

# Register your models here.

from .models import AdminStaff
from .models import Student,Subject, Attendance


@admin.register(AdminStaff)
class AdminStaffAdmin(admin.ModelAdmin):
    # Fields to display in the list view
    list_display = ('id', 'faculty_id', 'name', 'username', 'email', 'phone')
    
    # Add search functionality for specific fields
    search_fields = ('faculty_id', 'name', 'username', 'email', 'phone')
    
    # Add filtering options
    list_filter = ('faculty_id',)
    
    # Enable clickable links for certain fields
    ordering = ('id',)  # Order by ID in ascending order


# Register Student and Subject models
admin.site.register(Student)


# Register Attendance with the custom admin class
@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'hour_no','status', 'date')  # Fields to show in admin panel
    list_filter = ('subject', 'status', 'date')  # Filters for easy searching
    search_fields = ('student__name', 'student__reg_no', 'subject__name')  # Search bar

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'branch']
    list_filter = ['branch']

   