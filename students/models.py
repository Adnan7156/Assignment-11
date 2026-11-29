from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    age = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(100)])
    department = models.CharField(max_length=50)

    def __str__(self):
        return self.name
