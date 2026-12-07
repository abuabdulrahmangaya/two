from django.db import c

# Create your models here.
class Member(models.Model):
    first_name=models.CharField(max_length=200)
    last_name=models.CharField(max_length=200)