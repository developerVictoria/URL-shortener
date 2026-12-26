from django.urls import path
from . import views

urlpatterns = [
    path("<str:url>", views.ProcessRequest.as_view(), name="url")
]