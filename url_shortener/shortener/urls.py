from django.urls import path
from . import views
from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    path("<str:shortCode>", views.ProcessRequest.as_view(), name="get"),
    path("", csrf_exempt(views.ProcessRequest.as_view()), name="post"),
    path("<str:shortCode>", csrf_exempt(views.ProcessRequest.as_view()), name="put"),
    path("<str:shortCode>", csrf_exempt(views.ProcessRequest.as_view()), name="delete")


]