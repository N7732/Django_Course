from django.db import models

# Create your models here.
class Members(models.Model):
    Name=models.CharField(max_length=100)
    Age=models.IntegerField()
    Email=models.EmailField()
def __str__(self):
    return f"{self.Name} - {self.Email}"
