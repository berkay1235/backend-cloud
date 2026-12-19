from django.urls import include, path

urlpatterns = [
    path("", include("imageapi.urls")),
]
