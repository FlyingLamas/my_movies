from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import date, datetime

# Create your models here.

def current_year():
    return date.today().year

class Movie(models.Model):
    title = models.CharField(max_length = 100)
    year = models.IntegerField(validators = [MinValueValidator(1900), MaxValueValidator(current_year())])
    slug = models.SlugField(unique = True, max_length = 200, blank = True)

    def __str__(self):
        return self.title
