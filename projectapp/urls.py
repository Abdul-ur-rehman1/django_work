from django.urls import path 
from .views import index, userfunc 

urlpatterns = [
    path('', index),
    path('user', userfunc),
]
