
from django.contrib import admin
from .models import Complaint

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "subject",
        "category",
        "status",
        "created_at",
    )

    list_filter = ("category", "status", "created_at")

    search_fields = (
        "user__username",
        "subject",
        "description",
    )

    readonly_fields = ("created_at", "updated_at")

    fields = (
        "user",
        "category",
        "subject",
        "description",
        "status",
        "admin_response",
        "created_at",
        "updated_at",
    )