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
    last_review_completed = models.BooleanField(default=False)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    
    def make_next_review(self, score): 
    
        if self.last_review_completed == True:
            
            self.next_review = date.today()
            numbers_of_nextdays = 0
        
            match score:
                case 1:
                    numbers_of_nextdays +=1
                    self.next_review += timedelta(days=numbers_of_nextdays)
                case 2:
                    numbers_of_nextdays += 2
                    self.next_review += timedelta(days=numbers_of_nextdays)
                case 3: 
                    numbers_of_nextdays += 4
                    self.next_review += timedelta(days=numbers_of_nextdays)
                case 4:
                    numbers_of_nextdays += 5
                    self.next_review += timedelta(days=numbers_of_nextdays)
                case 5:
                    numbers_of_nextdays += 7
                    self.next_review += timedelta(days=numbers_of_nextdays)
        
    
    #criar lógica de próxima revisão
 