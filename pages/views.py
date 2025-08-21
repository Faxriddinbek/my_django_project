from django.http import HttpResponse
from django.shortcuts import render

def home_page_views(request):
    return render(request, 'index.html')

def hobby_page_views(request):
    return render(request, 'hobby.html')
def teacher_page_views(request):
    return render(request, 'teacher.html')