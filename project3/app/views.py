from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def Lakshmi(request):
    return HttpResponse('Lakshmi is the last girl in house')

def Ammulu(request):
    return HttpResponse('<h1><i><marquee>I love u Amma</marquee></i></h1>')

def Teja(request):
    return HttpResponse('''<h1>
Teja is innocent boy</h1>                       
''')
