from django.urls import path
from . import views

urlpatterns = [
    path("buy/<int:file_id>/", views.buy_file, name="buy_file"),
    path("my/", views.my_orders, name="my_orders"),
]

