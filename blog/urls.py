from tkinter.font import names

from django.contrib import admin
from django.urls import path
from .views import home, Project, Blog

urlpatterns = [
    path('', home, name='home'),
    path('projects/' ,Project, name='projects'),
    path('blog/',Blog, name="blog-article"),
]
