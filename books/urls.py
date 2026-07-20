from django.urls import path
from .views import BooksListApiView, CarsListApiView, PersonsListApiView

urlpatterns = [
    path('kitoblar/', BooksListApiView.as_view(), name='barcha_kitoblar'),
    path('car/', CarsListApiView.as_view(), name='barcha_mashinalar'),
    path('persons/', PersonsListApiView.as_view(), name='barcha_odamlar'),
]
