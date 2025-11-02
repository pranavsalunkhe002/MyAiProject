from django.urls import path
from . import views

urlpatterns = [
    # Students
    path('', views.student_list, name='student_list'),  # List of students
    path('student/add/', views.student_add, name='student_add'),
    path('edit/<int:pk>/', views.student_edit, name='student_edit'),
    path('delete/<int:pk>/', views.student_delete, name='student_delete'),

    # Grades
    path('grades/', views.grade_list, name='grade_list'),
    path('grade/add/', views.grade_add, name='grade_add'),
    path('grade/edit/<int:pk>/', views.grade_edit, name='grade_edit'),
    path('grade/delete/<int:pk>/', views.grade_delete, name='grade_delete'),

    # Attendance
    path('attendances/', views.attendance_list, name='attendance_list'),
    path('attendance/add/', views.attendance_add, name='attendance_add'),
    path('attendance/edit/<int:pk>/', views.attendance_edit, name='attendance_edit'),
    path('attendance/delete/<int:pk>/', views.attendance_delete, name='attendance_delete'),
]
