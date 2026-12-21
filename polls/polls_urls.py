from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("createsubject/", views.crate_subject, name="subject"),
    path("showsubject/", views.show_subject, name="show_subject")
]