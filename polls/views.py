from django.http import HttpResponse
from django.contrib.auth.models import User
from .models import Subject


def home(request):
    return HttpResponse("This is the home page!")

    # 1 - criar tela de login e cadastro
    # 2 - criar tela para escolher opção de criar tópico, próxima revisão e etc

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

