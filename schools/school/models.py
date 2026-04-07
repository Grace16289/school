from django.db import models

class School(models.Model):
    name=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    telephoneno=models.CharField(max_length=11,unique=True)


    def __str__(self):
        return self.name
