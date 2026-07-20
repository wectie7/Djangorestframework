from django.db import models

# Create your models here.
class Book(models.Model):
    Name = models.CharField(max_length=100)
    Muallif = models.CharField(max_length=100)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    sahifalar_soni = models.IntegerField()
    def __str__(self):
        return self.Name
class Car(models.Model):
    Nomi = models.CharField(max_length=100)
    Modeli = models.CharField(max_length=100)
    Narxi = models.DecimalField(max_digits=10, decimal_places=2)
    Sanasi = models.DateTimeField()
    def __str__(self):
        return self.Nomi
class Person(models.Model):
    Ism = models.CharField(max_length=100)
    Familiya = models.CharField(max_length=100)
    Tugilgan_sanasi = models.DateTimeField
    ish = models.CharField(max_length=100)
    def __str__(self):
        return self.Ism
