"""Defines URL patterns for accounts."""

from django.urls import path, include

from . import views


app_name = 'accounts'
urlpatterns = [
    # Ввімкнути URL авторизації по умовчанню.
    path('', include('django.contrib.auth.urls')),
    # Строрінка реєстрації.
    path('register/', views.register, name='register'),
    
]