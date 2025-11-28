from django.urls import path
from django.shortcuts import redirect
from . import views
from .views import managestu


urlpatterns = [
    path('', lambda request: redirect('login_admin')),  # Redirect /adminpanel to login
    path('login/', views.login_admin, name='login_admin'),  
    path('register/', views.register_admin, name='register_admin'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('logout/', views.logout_admin, name='logout_admin'),
    path('reset-password/', views.reset_password, name='reset_password'), 
    path('managestu/', views.managestu, name='managestu'),
    path('students/', views.student_list, name='student_list'),
    path('managefac/', managestu, name='managefac'),
      
]
