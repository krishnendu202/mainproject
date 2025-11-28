from django.urls import path
from . import views
from .views import get_students  
from .views import generate_attendance_report, generate_attendance_excel
from django.contrib.auth.views import LogoutView
urlpatterns = [
    path('', views.index, name='index'),
    path('faculty_dashboard/', views.faculty_dashboard, name='faculty_dashboard'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout, name='logout'),  # Ensure trailing slash
    path('about/', views.about, name='about'),
    path('admind/', views.admind, name='admind'),
    path('student/', views.student, name='student'),
    path('contact/', views.contact, name='contact'),
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),  # Admin dashboard
    path('what_we_do/', views.what_we_do, name='what_we_do'),
    path('login/faculty/', views.login_faculty, name='login_faculty'),
    #path('login/admin/', views.login_admin, name='login_admin'),
    path('login/student/', views.login_student, name='login_student'),
    path('faculty/dashboard/student/<str:reg_no>/', views.student_dashboard, name='student_dashboard'),
    path('register/student/', views.student_register, name='student_register'),
    # Other URLs
    #path('student_dashboard/', views.student_dashboard, name='student_dashboard'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('students_list/', views.get_students, name='students_list'),
    path('managestu/', views.managestu, name='managestu'),
    path('mca_s1/', views.mca_s1_students, name='mca_s1_students'),
    path('mca_s3/', views.mca_s3_students, name='mca_s3_students'),
    path('attendance/mca_s1/',views.mca_s1_attendance, name='mca_s1_attendance'),
    path('attendance/mca_s3/', views.mca_s3_attendance, name='mca_s3_attendance'),
    path('attendance-report/pdf/', generate_attendance_report, name='generate_attendance_report'),
    path('attendance-report/excel/', generate_attendance_excel, name='generate_attendance_excel'),
    path('faculty/dashboard/', views.faculty_dashboard, name='faculty_dashboard'),
    path('faculty/attendance/', views.faculty_attendance, name='faculty_attendance'),
    path('faculty/students/', views.faculty_students, name='faculty_students'),
    path('faculty/profile/', views.faculty_profile, name='faculty_profile'),
    path('faculty/logout/', LogoutView.as_view(next_page='login'), name='faculty_logout'),
    path('faculty/mark-attendance/', views.markattend, name='markattend'),
    path('faculty/mark-attendance/mcas1/', views.mark_attendance_s1, name='markattends1'),
    path('faculty/mark-attendance/mcas3/', views.mark_attendance_s3, name='markattends3'),
    path('manage/', views.manage_students1, name='manage_students1'),
    path('manage/', views.manage_students3, name='manage_students3'),
    #path('edit_student/<int:student_id>/',  views.edit_student, name='edit_student'),
    path('faculty/manage-students/', views.faculty_manage_students, name='faculty_manage_students'),
    path('faculty/edit-student/<int:student_id>/', views.edit_student_faculty, name='editstufac'),
    path('faculty/delete-student/<int:student_id>/', views.delete_student_faculty, name='delete_student_faculty'),
    path('admin/add-subject/s1/', views.add_subject_s1, name='add_subject_s1'),
    path('admin/add-subject/s3/', views.add_subject_s3, name='add_subject_s3'),
     path('manage-faculty/', views.manage_faculty, name='manage_faculty'),
    path("view-attendance/", views.view_attendance, name="view_attendance"),
     path('view_attendenceforstu/<str:reg_no>/',views. view_attendenceforstu, name='view_attendenceforstu'),
    path('student/view_subjects/<str:reg_no>/', views.view_subjects, name='view_subjects'),
    path('student/logout/', views.logout_student, name='logout_student'),
    path('student/<str:reg_no>/target/', views.target, name='target'),
    path('student-feedback/<str:reg_no>/', views.student_feedback, name='student_feedback'),

]






   


