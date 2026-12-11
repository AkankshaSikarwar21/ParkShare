
from django.urls import path
from . import views

urlpatterns = [
    path("", views.my_bookings, name="my_bookings"),

    path(
        "create/<int:parking_id>/",
        views.create_booking,
        name="create_booking"
    ),

    path(
        "<int:booking_id>/cancel/",
        views.cancel_booking,
        name="cancel_booking"
    ),

    path(
        "<int:booking_id>/update/<str:status>/",
        views.update_booking_status,
        name="update_booking_status"
    ),
]