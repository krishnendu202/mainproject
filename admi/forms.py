from django import forms
from .models import AdminStaff, Student,Attendance, Subject

# Admin Staff Profile Form
class AdminStaffProfileForm(forms.ModelForm):
    class Meta:
        model = AdminStaff
        fields = ['faculty_id', 'name', 'username', 'email', 'phone', 'password']
        widgets = {
            'password': forms.PasswordInput(),
        }

# Student Form
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'reg_no', 'branch', 'year_of_joining', 'email', 'phone_no']

# Login Form
class LoginForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)

# Faculty Profile Form
class FacultyProfileForm(forms.ModelForm):
    class Meta:
        model = AdminStaff
        fields = ['faculty_id', 'name', 'username', 'email', 'phone']  
class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student', 'subject', 'status']

    def __init__(self, *args, **kwargs):
        subject = kwargs.pop('subject', None)  # Pass the subject when initializing the form
        super().__init__(*args, **kwargs)
        
        if subject:
            self.fields['subject'].initial = subject
