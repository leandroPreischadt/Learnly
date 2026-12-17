from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return HttpResponse("This is the home page!")
    #criar sistemas de escolha para criar assunto, tópicos, proxima revisão e etc
    
def crate_subject(request):
    return HttpResponse("Aqui você irá criar seu subject")

def create_topic(request): pass

def show_review(reequest): pass

def show_topics(request): pass

def show_subject(request): pass

def make_next_review(request): pass
