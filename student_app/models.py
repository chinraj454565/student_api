from django.db import models
from django.contrib.auth.models import User



class StudentModel(models.Model):
    name=models.CharField(max_length=20)
    std_class=models.IntegerField()
    age=models.IntegerField()
    yearofJoining=models.IntegerField()
    




    
    
    
    