from django.db import models

# Create your models here.
class Doctor(models.Model):
    name=models.CharField(max_length=100)
    avatar=models.CharField(max_length=1000)
    specialization=models.CharField(max_length=100)
    experience=models.IntegerField()
    degree = models.CharField(max_length=100)
    about=models.TextField()
    hospital_name=models.CharField(max_length=100)
    

    
