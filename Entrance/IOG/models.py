from django.db import models

# Create your models here.
class Members(models.Model):
    First_name=models.CharField(max_length=30)
    Last_name=models.CharField(max_length=20)
    Email=models.EmailField(max_length=50)
    Age=models.IntegerField(max_length=2)
    File=models.FileField(upload_to="Quiz/")
