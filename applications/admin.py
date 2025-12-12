from django.contrib import admin
from .models import Applicant

@admin.register(Applicant)
class ApplicantAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'applied_role', 'experience', 'status', 'created_at')
    list_filter = ('status', 'applied_role')
    search_fields = ('full_name', 'email', 'skills')

