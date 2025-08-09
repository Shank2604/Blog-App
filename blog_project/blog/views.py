from django.shortcuts import render
from .models import BlogPost

def homepage(request):
    blogs = BlogPost.objects.all()
    return render(request, 'home.html', {'blogs' : blogs})

def detailblogs(request):
    blogs = BlogPost.objects.all()
    return render(request, 'detail.html', {'blogs' : blogs})