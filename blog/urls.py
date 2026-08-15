from tkinter.font import names

from django.contrib import admin
from django.urls import path
from .views import home, Project, Blog_article ,Blog,Case_Study

urlpatterns = [
    path('', home, name='home'),
    path('projects/' ,Project, name='projects'),
    path('blog_article/',Blog_article, name="blog-article"),
    path('blog/', Blog, name="blog"),
    path('study/', Case_Study, name="case"),
]
