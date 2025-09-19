from django.db import models

# Create your models here.
class Books(models.Model):
    Name=models.CharField(max_length=20)
    Author=models.CharField(max_length=20)
def __str__(self):
    return f"{self.Name},{self.Author}"



