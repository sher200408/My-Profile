from functools import total_ordering

from django.shortcuts import render, redirect
from .models import Post, Projects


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

def Project(request):
    category = request.GET.get('category')
    if category:
        projects = Projects.objects.filter(category=category)   # ✅ Projects (model)
    else:
        projects = Projects.objects.all()                        # ✅ Projects (model)

    total_count = projects.count()

    context = {
        'projects':projects,
        'total_count':total_count,
    }

    return render(request, 'projects.html', context)

