from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth.hashers import make_password, check_password
from .models import AdminStaff, Student
from .forms import AdminStaffProfileForm, StudentForm, LoginForm
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.core.mail import send_mail
from django.urls import reverse
from django.http import JsonResponse
from .models import Student_Registeration
from .models import Subject  # Add this if missing
from .models import Attendance  
from django.http import HttpResponse
from .models import Attendance
from .forms import FacultyProfileForm 
from .models import Subject
from .models import Faculty
# Predefined credentials (for simplicity, stored in memory for now)
ADMIN_STAFF = []

def index(request):
    return render(request, 'index.html')

from .models import AdminStaff  # Ensure this is your faculty model

@login_required
def faculty_dashboard(request):
    """Fetch the logged-in faculty details and pass it to the template."""
    faculty = None
    if 'faculty_id' in request.session:  # Check if faculty is logged in
        try:
            faculty = AdminStaff.objects.get(id=request.session['faculty_id'])
        except AdminStaff.DoesNotExist:
            faculty = None  

    return render(request, "faculty_dashboard.html", {"faculty": faculty})



def register_view(request):
    if request.method == "POST":
        faculty_id = request.POST.get("faculty_id")
        name = request.POST.get("name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("password")

        if hasattr(AdminStaff, 'faculty_id') and faculty_id is None:
            return HttpResponse("Faculty ID is required!")

        if AdminStaff.objects.filter(username=username).exists():
            return HttpResponse("Username already exists!")
        if AdminStaff.objects.filter(email=email).exists():
            return HttpResponse("Email already exists!")
        if AdminStaff.objects.filter(phone=phone).exists():
            return HttpResponse("Phone number already exists!")

        hashed_password = make_password(password)

        admin = AdminStaff(
            name=name,
            username=username,
            email=email,
            phone=phone,
            password=hashed_password,  
        )
        
        if hasattr(AdminStaff, 'faculty_id'):
            admin.faculty_id = faculty_id
            
        admin.save()

        # 🔹 Add success message
        messages.success(request, "Registration Successful! You can now log in.")

        return redirect('login')  

    return render(request, "register.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            faculty = AdminStaff.objects.get(username=username)  # Fetch faculty
            if check_password(password, faculty.password):
                # ✅ Ensure correct faculty details are stored in session
                request.session['faculty_id'] = faculty.id  
                request.session['faculty_name'] = faculty.name  

                print("DEBUG: Logged in Faculty ->", faculty.name)  # ✅ Debugging output

                messages.success(request, "Login successful!")
                return redirect('faculty_dashboard')  
            else:
                messages.error(request, "Invalid password!")
                return redirect('login')  # Redirect back to login on failure
        except AdminStaff.DoesNotExist:
            messages.error(request, "Invalid username!")
            return redirect('login')

    return render(request, "login.html")

def logout(request):
    if 'username' in request.session:
        request.session.flush()
        return redirect('login')

@login_required
  # Create this form

@login_required
 # Import the form

@login_required
def faculty_profile(request):
    """Fetch and display the logged-in faculty details and allow updates."""
    
    faculty_id = request.session.get('faculty_id')  # Fetch from session
    print("DEBUG: Logged Faculty ID from session ->", faculty_id)  # ✅ Print faculty ID for debugging

    if not faculty_id:
        messages.error(request, "Session expired. Please log in again.")
        return redirect('login')  
    
    # Fetch faculty details using ID
    faculty = get_object_or_404(AdminStaff, id=faculty_id)
    print("DEBUG: Faculty Fetched from DB ->", faculty.name)  # ✅ Print fetched faculty name

    if request.method == 'POST':
        form = FacultyProfileForm(request.POST, instance=faculty)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('faculty_profile')  # Redirect after saving changes
    else:
        form = FacultyProfileForm(instance=faculty)  # Load form with faculty data

    return render(request, 'faculty_profile.html', {'form': form, 'faculty': faculty})

def about(request):
    return render(request, 'about.html')

def admind(request):
    return render(request, 'admind.html')

def student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = StudentForm()

    students = Student.objects.all()
    return render(request, 'students.html', {'form': form, 'students': students})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Example: Sending an email (optional)
        send_mail(
            subject=f'Query from {name}',
            message=message,
            from_email=email,
            recipient_list=['support@example.com'],  
        )

        messages.success(request, 'Your message has been sent. We will get back to you soon!')
        return render(request, 'contact.html')

    return render(request, 'contact.html')

def admin_dashboard(request):
    try:
        admin = AdminStaff.objects.get(username=request.user.username)
    except AdminStaff.DoesNotExist:
        admin = None

    if request.method == "POST":
        admin.name = request.POST.get("name")
        admin.email = request.POST.get("email")
        admin.phone = request.POST.get("phone")
        admin.save()
        messages.success(request, "Details updated successfully!")
        return redirect('admin_dashboard')

    return render(request, "admind.html", {"admin": admin})

def what_we_do(request):
    return render(request, 'what_we_do.html')

def login_faculty(request):
    return render(request, 'faculty_login.html')

def login_admin(request):
    return render(request, 'login_admin.html')

def login_student(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            try:
                # Get the student by username
                student = Student.objects.get(username=username)
                
                # Check the password (ensure password is stored securely, use check_password if hashed)
                if student.password == password:
                    # Log the student in manually (you can also use Django's built-in authenticate/login mechanism)
                    request.session['student_id'] = student.id
                    request.session['student_username'] = student.username

                    # Successful login
                    messages.success(request, "Login successful!")
                    
                    # Redirect to student dashboard with reg_no
                    return redirect('student_dashboard', reg_no=student.reg_no)
                else:
                    messages.error(request, "Invalid password")
            except Student.DoesNotExist:
                messages.error(request, "Invalid username")

    else:
        form = LoginForm()

    return render(request, 'login_student.html', {'form': form})
def student_register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        name = request.POST.get("name")
        reg_no = request.POST.get("reg_no")
        branch = request.POST.get("branch")
        year_of_joining = request.POST.get("year_of_joining")
        email = request.POST.get("email")
        phone_no = request.POST.get("phone_no")

        # Validation logic
        if Student.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect("student_register")

        if Student.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("student_register")

        # Save the data to the database
        student = Student(
            username=username,
            password=password,  # In a real app, hash the password using make_password()
            name=name,
            reg_no=reg_no,
            branch=branch,
            year_of_joining=year_of_joining,
            email=email,
            phone_no=phone_no,
        )
        student.save()

        # Success message
        messages.success(request, "Registration successful!")
        return redirect("login_student")

    return render(request, 'student_registeration.html')


def student_dashboard(request, reg_no):
    student = get_object_or_404(Student, reg_no=reg_no)

    # Total and attended classes
    total_classes = Attendance.objects.filter(student=student).count()
    attended_classes = Attendance.objects.filter(student=student, status="Present").count()
    
    # Attendance percentage
    attendance_percentage = (attended_classes / total_classes) * 100 if total_classes > 0 else 0

    # Target Attendance Calculation (75%)
    target_percentage = 75
    required_attendance = (target_percentage / 100) * total_classes
    classes_needed = max(0, int(required_attendance - attended_classes))  # Prevent negative values

    context = {
        'student': student,
        'total_classes': total_classes,
        'attended_classes': attended_classes,
        'attendance_percentage': round(attendance_percentage, 2),
        'classes_needed': classes_needed,  # New field for the template
    }

    return render(request, 'student_dashboard.html', context)

def admin_dashboard(request):
    if request.session.get('is_admin', False):
        return render(request, 'admin_dashboard.html')
    return redirect('login_admin') 
def get_students(request):
    branch = request.GET.get('branch', '')
    subject = request.GET.get('subject', '')

    students = Student_Registeration.objects.all()

    if branch:
        students = students.filter(branch=branch)

    if subject:
        students = students.filter(subject=subject)

    student_list = list(students.values('name', 'student_id', 'attendance', 'branch', 'subject'))

    return JsonResponse({'students': student_list})
from .models import Student_Registeration  # Import your student model

from .models import Student  # Import your Student model

def mca_s1_students(request):
    students = Student.objects.filter(branch='MCA S1')  # Filter students in MCA Semester 1
    context = {'students': students}
    return render(request, 'mca_s1.html', context)
def mca_s3_students(request):
    students = list(Student.objects.filter(branch="MCA S3"))  # Convert QuerySet to a list

    context = {'students': students}
    return render(request, 'mca_s3.html', context)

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
def mca_s1_attendance(request):
    students = Student.objects.filter(branch="MCA S1")
    subjects = Subject.objects.filter(branch="MCA S1")
    attendance_records = Attendance.objects.filter(subject__branch="MCA S1")  # ✅ Fixed filter

    context = {
        'students': students,
        'subjects': subjects,
        'attendance_records': attendance_records,
    }
    return render(request, 'mca_s1_attendance.html', context)
def mca_s3_attendance(request):
    students = Student.objects.filter(branch="MCA S3")
    subjects = Subject.objects.filter(branch="MCA S3")
    attendance_records = Attendance.objects.filter(subject__branch="MCA S3")  # ✅ Fixed filter

    context = {
        'students': students,
        'subjects': subjects,
        'attendance_records': attendance_records,
    }
    return render(request, 'mca_s3_attendance.html', context)


from .models import Attendance

def generate_attendance_report(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="attendance_report.pdf"'

    p = canvas.Canvas(response)
    p.drawString(100, 800, "Attendance Report - MCA Semester 3")

    y = 780  # Start position
    attendance_records = Attendance.objects.all()

    for record in attendance_records:
        y -= 20  # Move down
        p.drawString(100, y, f"{record.student.name} | {record.subject.name} | {record.date} | {record.status}")

    p.showPage()
    p.save()
    return response
def generate_attendance_excel(request):
    attendance_records = Attendance.objects.all().values('student__name', 'subject__name', 'date', 'status')

    df = pd.DataFrame(attendance_records)
    df.columns = ['Student', 'Subject', 'Date', 'Status']  # Renaming columns

    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = 'attachment; filename="attendance_report.xlsx"'
    df.to_excel(response, index=False)
    
    return response
def manage_faculty(request):
    faculty_list = AdminStaff.objects.all()  # Fetch all registered faculty members
    return render(request, 'managefac.html', {'faculty_list': faculty_list})  
def faculty_attendance(request):
    return render(request, 'faculty_attendance.html')
def faculty_students(request):
    return render(request, 'faculty_students.html') 
def markattend(request):  # Ensure the function name matches
    branch = request.GET.get('branch', 'MCA S1')  
    students = Student_Registeration.objects.filter(branch=branch)  

    if request.method == 'POST':
        for student in students:
            attendance_status = request.POST.get(f'attendance_{student.id}')
            if attendance_status is not None:
                student.attendance = int(attendance_status)  
                student.save()

        messages.success(request, f"Attendance for {branch} marked successfully!")
        return redirect(f"{request.path}?branch={branch}")  

    return render(request, 'markattend.html', {'students': students, 'branch': branch})  
from .models import Student_Registeration, Attendance, Subject

def markattend(request):
    """Mark attendance for students in MCA S1 and MCA S3."""

    # Get selected branch (defaults to None if not selected)
    branch = request.GET.get('branch', '')

    # Fetch students based on selected branch
    students = Student_Registeration.objects.filter(branch=branch) if branch else None

    if request.method == 'POST' and students:
        for student in students:
            attendance_status = request.POST.get(f'attendance_{student.id}')
            if attendance_status is not None:
                # Save attendance status for each student
                attendance, created = Attendance.objects.get_or_create(
                    student=student,
                    defaults={'status': attendance_status}
                )
                if not created:
                    attendance.status = attendance_status
                    attendance.save()

        messages.success(request, f"Attendance for {branch} marked successfully!")
        return redirect(f"{request.path}?branch={branch}")

    return render(request, 'markattend.html', {
        'students': students,
        'branch': branch
    })
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils.dateparse import parse_date
from admi.models import Student, Subject, Attendance

def mark_attendance_s1(request):
    if request.method == "POST":
        date_str = request.POST.get("attendance_date", "").strip()
        subject_name = request.POST.get("subject_name", "").strip()
        hour_no = request.POST.get("hour_no", "").strip()  # Capture hour_no from the form

        if not date_str:
            messages.error(request, "⚠ Please select a valid date.")
            return redirect("markattends1")

        # Ensure `date_str` is valid before parsing
        try:
            date = parse_date(date_str)
            if date is None:
                raise ValueError("Invalid Date Format")
        except ValueError:
            messages.error(request, "⚠ Invalid date format. Please select a correct date.")
            return redirect("markattends1")

        if not subject_name:
            messages.error(request, "⚠ Please select a subject.")
            return redirect("markattends1")
        
        if not hour_no:
            messages.error(request, "⚠ Please select an hour.")
            return redirect("markattends1")

        # Get the subject for MCA S1
        try:
            subject = Subject.objects.get(name=subject_name, branch="MCA S1")
        except Subject.DoesNotExist:
            messages.error(request, "⚠ Invalid subject selected.")
            return redirect("markattends1")

        print(f"✅ Processing Attendance for Date: {date}, Subject: {subject.name}, Hour: {hour_no}")

        # Process attendance using reg_no instead of id
        for key, value in request.POST.items():
            if key.startswith("attendance_"):  
                reg_no = key.split("_")[1]  # Extract student reg_no
                try:
                    student = Student.objects.get(reg_no=reg_no)
                    status = "Present" if value == "Present" else "Absent"

                    # Save attendance record including hour_no
                    attendance, created = Attendance.objects.get_or_create(
                        student=student, subject=subject, date=date, hour_no=hour_no,
                        defaults={"status": status}
                    )
                    if not created:
                        attendance.status = status
                        attendance.save()

                    print(f"📌 {student.name} - {student.reg_no} - {subject.name} - {date} - {hour_no} - {status}")

                except Student.DoesNotExist:
                    messages.error(request, f"❌ Error: Student with Reg No {reg_no} not found.")
                    print(f"❌ Error: Student with Reg No {reg_no} not found.")

        messages.success(request, "✅ Attendance successfully recorded for MCA S1!")
        return redirect("markattends1")

    students = Student.objects.filter(branch="MCA S1")
    subjects = Subject.objects.filter(branch="MCA S1")
    return render(request, "markattends1.html", {"students": students, "subjects": subjects})


def mark_attendance_s3(request):
    if request.method == "POST":
        date_str = request.POST.get("attendance_date", "").strip()
        subject_name = request.POST.get("subject_name", "").strip()
        hour_no = request.POST.get("hour_no", "").strip()  # Capture hour_no from the form

        if not date_str:
            messages.error(request, "⚠ Please select a valid date.")
            return redirect("markattends3")

        # Ensure `date_str` is valid before parsing
        try:
            date = parse_date(date_str)
            if date is None:
                raise ValueError("Invalid Date Format")
        except ValueError:
            messages.error(request, "⚠ Invalid date format. Please select a correct date.")
            return redirect("markattends3")

        if not subject_name:
            messages.error(request, "⚠ Please select a subject.")
            return redirect("markattends3")
        
        if not hour_no:
            messages.error(request, "⚠ Please select an hour.")
            return redirect("markattends3")

        # Get the subject for MCA S3
        try:
            subject = Subject.objects.get(name=subject_name, branch="MCA S3")
        except Subject.DoesNotExist:
            messages.error(request, "⚠ Invalid subject selected.")
            return redirect("markattends3")

        print(f"✅ Processing Attendance for Date: {date}, Subject: {subject.name}, Hour: {hour_no}")

        # Process attendance using reg_no instead of id
        for key, value in request.POST.items():
            if key.startswith("attendance_"):  
                reg_no = key.split("_")[1]  # Extract student reg_no
                try:
                    student = Student.objects.get(reg_no=reg_no)
                    # Determine the status based on the value in the dropdown
                    status = "Present" if value == "Present" else "Absent"

                    # Save attendance record including hour_no
                    attendance, created = Attendance.objects.get_or_create(
                        student=student, subject=subject, date=date, hour_no=hour_no,
                        defaults={"status": status}
                    )
                    if not created:
                        # Update the status if the record already exists
                        attendance.status = status
                        attendance.save()

                    print(f"📌 {student.name} - {student.reg_no} - {subject.name} - {date} - {hour_no} - {status}")

                except Student.DoesNotExist:
                    print(f"❌ Error: Student with Reg No {reg_no} not found.")

        messages.success(request, "✅ Attendance successfully recorded for MCA S3!")
        return redirect("markattends3")

    students = Student.objects.filter(branch="MCA S3")
    subjects = Subject.objects.filter(branch="MCA S3")
    return render(request, "markattends3.html", {"students": students, "subjects": subjects})


from django.shortcuts import render, get_object_or_404, redirect
from .models import Student

def manage_students1(request):
    students = Student.objects.filter(branch="MCA S1")  # Fetch only MCA S1 students
    return render(request, 'manages1byfac.html', {'students': students})
def manage_students3(request):
    students = Student.objects.filter(branch="MCA S3")  # Fetch only MCA S1 students
    return render(request, 'manages3byfac.html', {'students': students})

def edit_student_faculty(request, student_id):
    """Allow faculty to edit student details"""
    student = get_object_or_404(Student, id=student_id)  # Fetch the student

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)  # Update student
        if form.is_valid():
            form.save()
            messages.success(request, "Student details updated successfully!")
            return redirect('faculty_manage_students')  # Redirect to list page
    else:
        form = StudentForm(instance=student)

    return render(request, 'edit_student_faculty.html', {'form': form, 'student': student})

def faculty_manage_students(request):
    """Fetch MCA S1 and MCA S3 students separately and pass them to the template."""
    mca_s1_students = Student.objects.filter(branch="MCA S1")
    mca_s3_students = Student.objects.filter(branch="MCA S3")

    return render(request, 'faculty_stumang.html', {
        'mca_s1_students': mca_s1_students,
        'mca_s3_students': mca_s3_students
    })
def edit_student_faculty(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST" and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return JsonResponse({"success": True, "message": "Student updated successfully!"})
        else:
            return JsonResponse({"success": False, "errors": form.errors}, status=400)

    form = StudentForm(instance=student)
    return render(request, "editstufac.html", {"form": form, "student": student})

def delete_student_faculty(request, student_id):
    """Allow faculty to delete a student."""
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    messages.success(request, "Student deleted successfully!")
    return redirect('faculty_manage_students')
from django.db import IntegrityError

def add_subject_s1(request):
    """Admin adds a new subject for MCA S1."""
    if request.method == "POST":
        subject_name = request.POST.get("subject_name")
        if subject_name:
            # Check if the subject already exists for MCA S1
            if not Subject.objects.filter(name=subject_name, branch="MCA S1").exists():
                try:
                    # Create a new subject for MCA S1
                    Subject.objects.create(name=subject_name, branch="MCA S1")
                    messages.success(request, f"Subject '{subject_name}' added for MCA S1!")
                except IntegrityError:
                    messages.warning(request, f"Subject '{subject_name}' already exists for MCA S1.")
                except Exception as e:
                    messages.error(request, f"Error adding subject: {e}")
            else:
                messages.warning(request, f"Subject '{subject_name}' already exists for MCA S1.")
        else:
            messages.error(request, "Subject name is required.")
    return redirect("admin_dashboard")

def add_subject_s3(request):
    """Admin adds a new subject for MCA S3."""
    if request.method == "POST":
        subject_name = request.POST.get("subject_name")
        if subject_name:
            Subject.objects.create(name=subject_name, branch="MCA S3")
            messages.success(request, f"Subject '{subject_name}' added for MCA S3!")
    return redirect("admin_dashboard")

def view_attendance(request):
    # Get the selected branch from the request
    branch = request.GET.get('branch', '')

    # Filter subjects based on the selected branch (MCA S1 or MCA S3)
    if branch == 'MCA S1':
        subjects = Subject.objects.filter(branch='MCA S1')  # Adjust as per your model
    elif branch == 'MCA S3':
        subjects = Subject.objects.filter(branch='MCA S3')  # Adjust as per your model
    else:
        subjects = Subject.objects.all()  # Default if no branch selected

    # Fetch the attendance records based on the branch, subject name, and date
    subject_name = request.GET.get('subject', '')
    date = request.GET.get('date', '')

    attendance_records = Attendance.objects.all()

    if branch:
        attendance_records = attendance_records.filter(student__branch=branch)
    if subject_name:
        attendance_records = attendance_records.filter(subject__name=subject_name)
    if date:
        attendance_records = attendance_records.filter(date=date)

    # Pass the filtered subjects and attendance records to the template
    return render(request, 'view_attendance.html', {
        'attendance_records': attendance_records,
        'subjects': subjects
    })

def view_attendenceforstu(request, reg_no):
    # Fetch the student using reg_no
    student = get_object_or_404(Student, reg_no=reg_no)

    # Get filter parameters from request
    selected_subject = request.GET.get('subject', '')
    selected_date = request.GET.get('date', '')

    # Fetch unique subjects that this student has attended
    subjects = Subject.objects.filter(attendance__student=student).distinct()

    # Fetch attendance records including hour_no
    attendance_records = Attendance.objects.filter(student=student).order_by('-date', 'hour_no')

    # Apply filters if selected
    if selected_subject:
        attendance_records = attendance_records.filter(subject__name=selected_subject)
    if selected_date:
        attendance_records = attendance_records.filter(date=selected_date)

    # Fetch total and attended classes
    total_classes = Attendance.objects.filter(student=student).count()
    attended_classes = Attendance.objects.filter(student=student, status="Present").count()

    # Calculate attendance percentage
    attendance_percentage = (attended_classes / total_classes * 100) if total_classes > 0 else 0

    # Calculate total hours attended
    total_hours = attendance_records.filter(status="Present").count()  # Assuming 1 hour per record

    # Prepare summary cards data
    summary_cards = [
        {"title": "Total Classes", "icon": "📅", "value": total_classes, "color_class": "text-primary"},
        {"title": "Classes Attended", "icon": "✅", "value": attended_classes, "color_class": "text-success"},
        {
            "title": "Attendance %",
            "icon": "📊",
            "value": f"{round(attendance_percentage, 2)}%",
            "color_class": "text-success" if attendance_percentage >= 75 else "text-danger"
        },
        {"title": "Total Hours", "icon": "⏰", "value": total_hours, "color_class": "text-warning"},
    ]

    context = {
        'student': student,
        'attendance_records': attendance_records,
        'summary_cards': summary_cards,  # Pass summary cards to UI
        'subjects': subjects,  # Pass subjects for filter dropdown
        'selected_subject': selected_subject,
        'selected_date': selected_date,
        'total_classes': total_classes,
        'attended_classes': attended_classes,
        'attendance_percentage': round(attendance_percentage, 2),
        'total_hours': total_hours,  # Pass total hours attended
    }

    return render(request, 'view_attendenceforstu.html', context)

def view_subjects(request, reg_no):
    student = get_object_or_404(Student, reg_no=reg_no)

    subjects = Subject.objects.filter(attendance__student=student).distinct()
    
    subject_data = []
    total_classes = 0
    attended_classes = 0

    for subject in subjects:
        total_sub_classes = Attendance.objects.filter(student=student, subject=subject).count()
        attended_sub_classes = Attendance.objects.filter(student=student, subject=subject, status="Present").count()
        percentage = (attended_sub_classes / total_sub_classes) * 100 if total_sub_classes > 0 else 0

        total_classes += total_sub_classes
        attended_classes += attended_sub_classes

        subject_data.append({
            'name': subject.name,
            'attended': attended_sub_classes,
            'total': total_sub_classes,
            'percentage': round(percentage),
        })

    absent_classes = total_classes - attended_classes if total_classes > 0 else 0

    context = {
        'student': student,
        'subject_data': subject_data,
        'total_classes': total_classes,
        'attended_classes': attended_classes,
        'absent_classes': absent_classes,
    }
    return render(request, 'view_subjects.html', context)
def logout_student(request):
    # Log out logic (using Django's built-in logout mechanism)
    logout(request)
    return redirect('login')

from django.shortcuts import render, get_object_or_404
from .models import Student, Attendance, Subject, Faculty

def target(request, reg_no):
    student = get_object_or_404(Student, reg_no=reg_no)

    subjects = Subject.objects.filter(attendance__student=student).distinct()
    total_subjects = subjects.count()
    target_percentage = 50  # Default target percentage

    subject_data = []
    for subject in subjects:
        total_classes = Attendance.objects.filter(student=student, subject=subject).count()
        attended_classes = Attendance.objects.filter(student=student, subject=subject, status="Present").count()
        absent_classes = total_classes - attended_classes
        percentage = (attended_classes / total_classes) * 100 if total_classes > 0 else 0

        required_attendance = (target_percentage / 100) * total_classes
        needed_hours = max(0, int(required_attendance - attended_classes))
        extra_hours = max(0, attended_classes - required_attendance)

        # Fetch the faculty who marked attendance for this subject (latest entry)
        latest_attendance = Attendance.objects.filter(student=student, subject=subject).order_by('-date').first()
        faculty_name = latest_attendance.faculty.name if latest_attendance and latest_attendance.faculty else "Unknown Faculty"

        subject_data.append({
            'name': subject.name,
            'total': total_classes,
            'attended': attended_classes,
            'absent': absent_classes,
            'percentage': round(percentage, 2),
            'needed_hours': needed_hours,
            'extra_hours': extra_hours,
            'faculty': faculty_name
        })

    context = {
        'student': student,
        'total_subjects': total_subjects,
        'target_percentage': target_percentage,
        'subject_data': subject_data,
    }

    return render(request, 'target.html', context)
from .models import StudentFeedback
def student_feedback(request, reg_no):
    if request.method == "POST":
        student_name = request.POST.get('student_name')
        feedback_text = request.POST.get('feedback')
        rating = request.POST.get('rating')

        # Save feedback to the database
        StudentFeedback.objects.create(
            student_name=student_name,
            feedback_text=feedback_text,
            rating=rating
        )

        messages.success(request, "Feedback submitted successfully!")
        return redirect('login_student')  # Redirect to login_student page

    return render(request, 'student_feedback.html', {'reg_no': reg_no})
