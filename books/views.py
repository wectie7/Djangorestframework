from django.shortcuts import render
from rest_framework import generics

from .models import Book, Car, Person
from .serializers import BookSerializer
from .serializers import CarSerializer
from .serializers import PersonSerializer

# Create your views here.
class BooksListApiView(generics.ListAPIView):
    serializer_class = BookSerializer
    queryset = Book.objects.all()
class CarsListApiView(generics.ListAPIView):
    serializer_class = CarSerializer
    queryset = Car.objects.all()
class PersonsListApiView(generics.ListAPIView):
    serializer_class = PersonSerializer
    queryset = Person.objects.all()