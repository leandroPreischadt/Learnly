from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100, blank=True, null="")
    password = models.IntegerField()

class Subject(models.Model):
    name = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

class Topic(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=100, blank=True, default="")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

class Review(models.Model):
    last_review = models.DateField(blank=True, null=True)
    next_review = models.DateTimeField()
    completed = models.BooleanField(default=False)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)