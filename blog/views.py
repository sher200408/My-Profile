from functools import total_ordering

from django.shortcuts import render, redirect
from .models import Post, Projects
import json

def home(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')


        Post.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        return redirect('home')

    return render(request, 'index.html')

# def Project(request):
#     category = request.GET.get('category')
#     if category:
#         projects = Projects.objects.filter(category=category)
#     else:
#         projects = Projects.objects.all()
#
#     total_count = projects.count()
#
#     context = {
#         'projects':projects,
#         'total_count':total_count,
#     }
#
#     return render(request, 'projects.html', context)

# def Project(request):
#     projectss = Projects.objects.prefetch_related('tools').all()
#
#     projects_data = []
#     for p in projectss:
#         projects_data.append({
#             'id': p.id,
#             'title': p.title,
#             'desc': p.description,
#             'url': p.link,
#             'category': p.category,
#             'categoryLabel': p.get_category_display(),
#             'tags': [tool.name for tool in p.tools.all()],
#             'image': p.image.url if p.image else '',
#         })
#     context = {
#         'projects_json': json.dumps(projects_data),
#     }
#
#     return render(request, 'projects.html', {'projects_data':projects_data})

def Project(request):
    projectss = Projects.objects.prefetch_related('tools').all()

    projects_data = []

    for p in projectss:
        projects_data.append({
            'id': p.id,
            'title': p.title,
            'desc': p.description,
            'url': p.link,
            'category': p.category,
            'categoryLabel': p.get_category_display(),
            'tags': [tool.name for tool in p.tools.all()],
            'image': p.image.url if p.image else '',
        })

    context = {
        'projects_data': projects_data,
        'projects_json': json.dumps(projects_data),
    }

    return render(request, 'projects.html', context)

def Blog_article(request):
    return render(request,'blog-article.html')

def Blog(request):
    return render(request,'blog.html')

def Case_Study(request):
    return render(request,'case-study.html')