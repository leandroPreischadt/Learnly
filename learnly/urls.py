
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

from polls import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", RedirectView.as_view(url="/home/", permanent=False)),
    path("home/", include("polls.polls_urls")),
]
