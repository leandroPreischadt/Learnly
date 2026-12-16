from pyexpat import model

from django.db import models
from django.db.models.fields import CharField
from django.forms.fields import IntegerField
from sqlalchemy import Null
from torch import mode



#Subject
#Topic
#Review

class Subject(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100)

class Topic(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=100, blank=True, default="")
    
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

class Review(models.Model):
    id = models.BigAutoField(primary_key=True)
    last_review = models.DateField(default=Null)
    next_review = models.DateTimeField()
    completed = models.BooleanField(default=False)
    
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)