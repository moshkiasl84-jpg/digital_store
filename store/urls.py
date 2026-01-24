from django.urls import path
from . import views

urlpatterns = [
    path("files/", views.file_list, name="file_list"),
    path("files/add/", views.add_file, name="add_file"),
    path("files/<int:pk>/", views.file_detail, name="file_detail"),
    path("add/", views.add_file, name="add_file"),
]

