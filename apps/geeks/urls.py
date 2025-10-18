from apps.geeks.views import geeks
from django.urls import path
urlpatterns = [
    path('', geeks, name='h'),
]