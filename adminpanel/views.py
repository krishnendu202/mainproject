from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth.hashers import check_password, make_password
from django.contrib.sessions.models import Session
from .models import Admin, Student  # Ensure the correct model is used
# adminpanel/views.py
from .models import Course, Student_Registeration

# Predefined admin login

def login_admin(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        print(f"🟢 Attempting login for: {username}")

        try:
            admin = Admin.objects.get(username=username)
            print(f"✅ Admin found: {admin.username}")

            if check_password(password, admin.password):
                request.session['is_admin'] = True
                request.session['admin_name'] = admin.username
                request.session.save()  # Ensure session is saved

                print("✅ Login successful! Redirecting to admin_dashboard...")
                return redirect('admin_dashboard')  # Redirect should work
            else:
                print("❌ Incorrect password")
                messages.error(request, "Invalid username or password!")
        except Admin.DoesNotExist:
            print("❌ Admin does not exist")
            messages.error(request, "Invalid username or password!")

    return render(request, 'login_admin.html')


# Admin password reset
def reset_password(request):
    if request.method == "POST":
        username = request.POST.get("username")  # Get username
        new_password = request.POST.get("new_password")

        try:
            admin = Admin.objects.get(username=username)
            admin.password = make_password(new_password)  # Hash password
            admin.save()
            messages.success(request, "Password has been updated successfully.")
            return redirect('login_admin')
        except Admin.DoesNotExist:
            messages.error(request, "Admin user not found!")

    return render(request, 'reset_password.html')


# Admin dashboard (session-based authentication)
def admin_dashboard(request):
    if request.session.get('is_admin', False):
        return render(request, 'admin_dashboard.html')
    return redirect('login_admin')  # Redirect to login if not an admin


# Admin logout
def logout_admin(request):
    request.session.flush()  # Clears all session data
    return redirect('login_admin')


# Admin registration
def register_admin(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        email = request.POST.get("email")

        # Check if username already exists
        if Admin.objects.filter(username=username).exists():
            messages.error(request, "Username already taken! Please choose a different one.")
            return render(request, 'register_admin.html')

        # Create new admin entry
        new_admin = Admin(username=username, password=make_password(password), email=email)
        new_admin.save()

        # Store session data and redirect to login page after registration
        request.session['is_admin'] = True
        request.session['admin_name'] = username
        return redirect('login_admin')

    return render(request, 'register_admin.html')


# Manage students (filter by branch and subject)
from django.shortcuts import render
from .models import Student  # Ensure you have a Student model

def managestu(request):
    branch = request.GET.get('branch', '')
    subject = request.GET.get('subject', '')

    # Filter students based on selected branch and subject
    students = Student_Registeration.objects.all()
    if branch:
        students = students.filter(branch=branch)
    if subject:
        students = students.filter(subject=subject)

    context = {
        'students': students,
        'selected_branch': branch,
        'selected_subject': subject
    }
    return render(request, 'managestu.html', context)

# Student list view (filtered)
def student_list(request):
    branch = request.GET.get('branch', None)
    subject = request.GET.get('subject', None)

    students = Student.objects.all()
    
    if branch:
        students = students.filter(branch=branch)
    
    if subject:
        students = students.filter(subject=subject)

    return render(request, 'student_list.html', {'students': students})
def faculty_dashboard(request):
    branch = request.GET.get('branch', '')
    subject = request.GET.get('subject', '')
    
    students = Student.objects.all()
    
    if branch:
        students = students.filter(branch=branch)
    if subject:
        students = students.filter(subject=subject)
    
    context = {
        'students': students,
        'selected_branch': branch,
        'selected_subject': subject
    }
    
    return render(request, 'managefac.html', context)
from .models import Course, Student_Registeration

def faculty_attendance(request):
    faculty = request.user.faculty  # Assuming Faculty is linked to User model via OneToOneField
    courses = faculty.courses.all()  # Assuming many-to-many relationship
    students = Student_Registeration.objects.filter(course__in=courses)
    
    return render(request, 'admi/faculty_attendance.html', {'students': students})
  # Ensure you have a model for feedback

