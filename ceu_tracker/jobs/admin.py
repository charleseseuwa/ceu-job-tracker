from django.contrib import admin
from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("client_name", "service_type", "status", "created_at")
    list_filter = ("service_type", "status")
    search_fields = ("client_name", "phone")