
from django.urls import path
from . import views

urlpatterns = [
    path("<int:booking_id>/", views.pay_booking, name="pay_booking"),
]