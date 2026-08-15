from django.contrib import admin
from django.template.defaultfilters import title

from .models import Post,Projects,Tool
# Register your models here.

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('name','email','subject','created_at','is_read')
    list_filter = ('is_read','created_at')
    search_fields = ('name','email','subject')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Projects)
class ProjectsAdmin(admin.ModelAdmin):
    list_display = ('title','slug','category','created_at')
    list_filter = ('title',)
    search_fields = ('title','slug','link')
    prepopulated_fields = {'slug':('title',)}