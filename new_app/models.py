from django.db import models
from django.db.models import Model


# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    phone_number = models.CharField(max_length=10)
