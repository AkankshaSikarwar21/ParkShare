
from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "seeker",
        "space",
        "start_time",
        "end_time",
        "total_amount",
        "status",
        "created_at",
    )

    list_filter = ("status", "created_at")
    search_fields = (
        "seeker__username",
        "space__title",
        "space__city",
    )

    readonly_fields = ("created_at",)