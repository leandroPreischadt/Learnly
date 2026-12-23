from django.http import HttpResponse, Http404
from django.contrib.auth.models import User
from .models import Subject
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.core.exceptions import ValidationError

def home(request): 
    return HttpResponse("Home page")

def register(request):
    
    if request.method == "POST":
        
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        
        if  not User.objects.filter(username=username).exists():
            
            User.objects.create_user(
                username=username,
                email=email,
                password=password
        )
            return redirect("home")
    return render(request, "register/register.html")

def user_login(request):
    
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        user = authenticate(username=username, password=password)
        
        if user is not None:
            login(request,user)
            return redirect("home")
    
    return render(request, "login/user_login.html")
        
        
def crate_subject(request):
    
    if request.method == "POST":
        
        user = request.user
        name = request.POST.get("name")

        if Subject.objects.filter(name=name).exists():
            raise ValidationError("This objects already exist")
        
        subject = Subject(name=name, user=user)
        subject.save()
        
        return redirect("home")
    
    return render(request, "subject/create_subject.html")
    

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

