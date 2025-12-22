from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def Dosa(request):
    return HttpResponse('I Like Dosa')

def Upma(request):
    return HttpResponse('I dose not like Upma')