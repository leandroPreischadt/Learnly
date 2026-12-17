from datetime import date, timedelta
from django.db import models
from django.conf import settings

class Subject(models.Model):
    name = models.CharField(max_length=100)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

class Topic(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=100, blank=True, default="")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

class Review(models.Model):
    last_review = models.DateField(blank=True, null=True)
    next_review = models.DateField(blank=True, null=True)
    completed = models.BooleanField(default=False)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    
    def make_next_review(self, score): 
    
        if self.completed == True:
            
            today = date.today()
            self.next_review = today
            days = 0
        
            match score:
                case 1:
                    days +=1
                    self.next_review = today + timedelta(days=days)
                case 2:
                    days += 2
                    self.next_review = today + timedelta(days=days)
                case 3: 
                    days += 4
                    self.next_review = today + timedelta(days=days)
                case 4:
                    days += 5
                    self.next_review = today + timedelta(days=days)
                case 5:
                    days += 7
                    self.next_review = today + timedelta(days=days)
        
    
    #criar lógica de próxima revisão
 