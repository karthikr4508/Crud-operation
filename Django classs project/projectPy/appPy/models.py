from django.db import models

# Create your models here.
class DETAILS(models.Model):
    Name=models.CharField(max_length=20)
    Phone=models.IntegerField()
    Email=models.CharField(max_length=25)
    Password=models.CharField(max_length=16)