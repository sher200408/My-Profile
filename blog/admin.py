from django.contrib import admin
from .models import Post,Projects
# Register your models here.

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('name','email','subject','created_at','is_read')
    list_filter = ('is_read','created_at')
    search_fields = ('name','email','subject')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)



@admin.register(Projects)
class ProjectsAdmin(admin.ModelAdmin):
    list_display = ('title','slug','category','created_at')
    list_filter = ('title','slug')
    search_fields = ('title','slug','link')