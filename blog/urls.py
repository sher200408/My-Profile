from django.contrib import admin
from django.urls import path
from .views import home, Project

urlpatterns = [
    path('', home, name='home'),
    path('projects/' ,Project, name='projects')
]
