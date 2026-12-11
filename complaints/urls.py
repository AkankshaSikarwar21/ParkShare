
from django.urls import path
from . import views

urlpatterns = [
    path("create/", views.create_complaint, name="create_complaint"),

    path("", views.my_complaints, name="my_complaints"),

    path(
        "<int:complaint_id>/",
        views.complaint_detail,
        name="complaint_detail"
    ),

    path(
        "<int:complaint_id>/delete/",
        views.delete_complaint,
        name="delete_complaint"
    ),
]