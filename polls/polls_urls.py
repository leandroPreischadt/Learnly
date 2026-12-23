from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("userlogin/", views.user_login, name="userlogin"),
    path("createsubject/", views.crate_subject, name="createsubject"),
]