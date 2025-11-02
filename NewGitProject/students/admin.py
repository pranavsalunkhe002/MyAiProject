from django.contrib import admin
from .models import Student, Grade, Attendance

# ---- Student Admin ----
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('roll_no', 'name', 'email', 'phone', 'created_at')
    search_fields = ('roll_no', 'name', 'email', 'phone')
    list_filter = ('created_at',)
    list_per_page = 25
    ordering = ('roll_no',)


# ---- Grade Admin ----
@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'marks', 'created_at')
    search_fields = ('student__name', 'subject')
    list_filter = ('subject', 'created_at')
    list_per_page = 25
    ordering = ('student', 'subject')


# ---- Attendance Admin ----
@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'date', 'status', 'created_at')
    search_fields = ('student__name',)
    list_filter = ('status', 'date')
    list_per_page = 25
    ordering = ('-date', 'student')
