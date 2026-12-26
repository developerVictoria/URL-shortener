from django.urls import path
from . import views

urlpatterns = [
    path('url', views.ProcessRequest.as_view())
]