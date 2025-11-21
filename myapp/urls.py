from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/edit/<int:id>/', views.edit_student, name='edit_student'),
    path('students/delete/<int:id>/', views.delete_student, name='delete_student'),
    path("staff/", views.staff_list, name="staff_list"),
    path("staff/add/", views.add_staff, name="staff_add"),
    path('subjects/', views.subject_list, name='subject_list'),
    path('subject/add/', views.subject_add, name='subject_add'),
    path("departments/", views.dept_list, name="dept_list"),
    path("departments/add/", views.dept_add, name="dept_add"),
]
