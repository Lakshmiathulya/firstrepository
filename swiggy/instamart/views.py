from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def chocolate(request):
    return HttpResponse('<h1>I love chocolate</h1>')

def Facecream(request):
    return HttpResponse('<h1>FaceCream</h1>')