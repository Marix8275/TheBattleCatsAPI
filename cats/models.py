from django.db import models

# Create your models here.

class Cat(models.Model):
    forms = [
        ("first form", "First Form"),
        ("second form", "Second Form"),
        ("third form", "Third Form"),
    ]
    form = models.CharField(choices=forms)
    name = models.CharField(max_length=100,unique=True)
    health = models.PositiveIntegerField()
    damage = models.PositiveIntegerField()
    speed = models.PositiveIntegerField()
    standingrange = models.PositiveIntegerField()
    description = models.CharField(blank=True)
    abilities = models.CharField(blank=True)
    imagelink = models.CharField(blank=True)

    def __str__(self):
        return f"{self.name} ({self.form})"
