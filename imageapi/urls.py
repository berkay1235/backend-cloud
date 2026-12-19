from django.urls import path

from . import views

urlpatterns = [
    path("", views.index),
    path("get/resolution", views.get_resolution),
]
