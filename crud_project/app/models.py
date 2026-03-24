from django.db import models
# app/models.py
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    birthdate = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name
# Create your models here.
