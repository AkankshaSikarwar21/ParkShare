
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path("search/", views.search_spaces, name="search_spaces"),

    path("add-space/", views.add_space, name="add_space"),

    path("my-spaces/", views.my_spaces, name="my_spaces"),

    path(
        "edit-space/<int:space_id>/",
        views.edit_space,
        name="edit_space"
    ),

    path(
        "delete-space/<int:space_id>/",
        views.delete_space,
        name="delete_space"
    ),
]
