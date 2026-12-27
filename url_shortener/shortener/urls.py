from django.urls import path
from . import views

urlpatterns = [
    path("<str:shortCode>", views.ProcessRequest.as_view(), name="shortCode")
]