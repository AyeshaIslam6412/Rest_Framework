from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField(blank=False,null=False)
    department = models.CharField(max_length=20,null=False,blank=False)
     