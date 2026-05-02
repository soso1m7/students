from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'major', 'created_at')

admin.site.register(Student, StudentAdmin)