from email.policy import HTTP

from django.http import HttpResponse
from django.contrib.auth.models import User
from urllib3 import HTTPResponse
from .models import Subject
from django.shortcuts import render, redirect


def register(request):
    
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        
        User.objects.create_user(
            username=username,
            email=email,
            password=password
    )
        
        return redirect("home")
    
    return render(request, "register/register.html")

def home(request): 
    return HttpResponse("Home page")
    
    
def create_user(request):pass

def crate_subject(request):
    return HttpResponse("Aqui você irá criar seu subject")

def create_topic(request): pass

def show_review(reequest): pass

def show_topics(request): pass

def show_subject(request):
    
    user = User.objects.get(username="leandro")
    
    subject = Subject()
    
    subjects = Subject.objects.filter(user=user)
    output = [subject.name for subject in subjects]
    return HttpResponse(output)

def scheduler_next_review(request): pass

